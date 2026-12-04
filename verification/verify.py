"""Dense finite-state checks for the collisional thermometry model."""

from itertools import combinations

import numpy as np
from numpy.testing import assert_allclose


ATOL = 2e-13
BASELINE = (1 / 4, 1 / 3, 1 / 2)  # thermal population, transfer, retention
EQUIVALENT = (3 / 10, 5 / 9, 3 / 4)


def bath(blocks, retention, pump):
    """Apply the bath to the mediator indices of each probe matrix block."""
    traces = np.trace(blocks, axis1=-2, axis2=-1)
    population = retention * blocks[..., 1, 1] + pump * traces
    evolved = np.sqrt(retention) * blocks
    evolved[..., 0, 0] = traces - population
    evolved[..., 1, 1] = population
    return evolved


def joint_density(transfer, initial_population, bath_schedule):
    """Construct the output and remaining mediator by direct Kraus propagation."""
    stay = np.diag([1.0, np.sqrt(1 - transfer)])
    click = -1j * np.sqrt(transfer) * np.array([[0, 1], [0, 0]])
    collision = (stay, click)
    initial = np.diag([1 - initial_population, initial_population])
    blocks = initial.reshape(1, 1, 2, 2)
    for wait in (*bath_schedule, None):
        old_size = blocks.shape[0]
        joined = np.empty((2 * old_size, 2 * old_size, 2, 2), dtype=complex)
        for row, left in enumerate(collision):
            for column, right in enumerate(collision):
                joined[row::2, column::2] = left @ blocks @ right.conj().T
        blocks = joined if wait is None else bath(joined, *wait)
    size = blocks.shape[0]
    return blocks.transpose(0, 2, 1, 3).reshape(2 * size, 2 * size)


def output_only(joint):
    """Trace out the final mediator, which is the last qubit."""
    return joint[0::2, 0::2] + joint[1::2, 1::2]


def invariants(parameters, ratio):
    p, s, lam = parameters
    return s * p * (1 - lam**ratio), (1 - s) * lam**ratio


def model(parameters, ratios, transfer=None):
    """Use the physical transfer or recode the same tensors at a fixed transfer."""
    actual_transfer = parameters[1]
    transfer = actual_transfer if transfer is None else transfer
    a, R = invariants(parameters, 1)
    initial = a / (transfer * (1 - R))
    schedule = []
    for ratio in ratios:
        a_r, R_r = invariants(parameters, ratio)
        schedule.append((R_r / (1 - transfer), a_r / transfer))
    return transfer, initial, schedule


def on_gauge(a, R, retention):
    transfer = 1 - R / retention
    p = a / (transfer * (1 - retention))
    return p, transfer, retention


def rotate_covariance(C, first, probability):
    """Update two adjacent modes with a number-conserving exchange."""
    stay, exchange = np.sqrt(1 - probability), -1j * np.sqrt(probability)
    rotation = np.eye(len(C), dtype=complex)
    rotation[first:first + 2, first:first + 2] = [[stay, exchange], [exchange, stay]]
    return rotation @ C @ rotation.conj().T


def joint_covariance(transfer, initial_population, bath_schedule):
    """Construct the Gaussian covariance using only one-particle rotations."""
    C = np.array([[initial_population]], dtype=complex)
    for wait in (*bath_schedule, None):
        count = len(C) - 1
        old_indices = [*range(count), count + 1]
        extended = np.zeros((count + 2, count + 2), dtype=complex)
        extended[np.ix_(old_indices, old_indices)] = C
        C = rotate_covariance(extended, count, transfer)
        if wait is not None:
            retention, pump = wait
            extended = np.zeros((len(C) + 1, len(C) + 1), dtype=complex)
            extended[:-1, :-1] = C
            extended[-1, -1] = pump / (1 - retention)
            C = rotate_covariance(extended, len(C) - 1, 1 - retention)[:-1, :-1]
    return C


def exterior_density(C):
    """Reconstruct a number-conserving Gaussian density from covariance minors."""
    count = len(C)
    remainder = np.eye(count) - C
    B = np.linalg.solve(remainder, C)
    normalization = np.linalg.det(remainder)
    density = np.zeros((2**count, 2**count), dtype=complex)
    density[0, 0] = normalization
    for weight in range(1, count + 1):
        basis = list(combinations(range(count), weight))
        indices = [sum(1 << (count - 1 - i) for i in word) for word in basis]
        for row, modes in zip(indices, basis):
            columns = B[np.asarray(modes)[None, :, None], np.asarray(basis)[:, None, :]]
            density[row, indices] = normalization * np.linalg.det(columns)
    return density


def amplitude_damping_kraus(retention, pump):
    """A common four-Kraus dilation for the loss and excitation mixtures."""
    thermal = pump / (1 - retention)
    stay = np.sqrt(retention)
    jump = np.sqrt(1 - retention)
    loss = np.array([[0, jump], [0, 0]])
    return (
        np.sqrt(1 - thermal) * np.diag([1, stay]),
        np.sqrt(1 - thermal) * loss,
        np.sqrt(thermal) * np.diag([stay, 1]),
        np.sqrt(thermal) * loss.T,
    )


def check_equivalent_streams():
    maximum = 0.0
    for count in range(1, 8):
        ratios = [1] * (count - 1)
        physical = output_only(joint_density(*model(BASELINE, ratios)))
        other = output_only(joint_density(*model(EQUIVALENT, ratios)))
        assert_allclose(physical, other, atol=ATOL, rtol=0)
        assert_allclose(np.trace(physical), 1, atol=ATOL, rtol=0)
        assert np.linalg.eigvalsh(physical).min() >= -ATOL
        maximum = max(maximum, np.max(np.abs(physical - other)))
    print(f"Fixed cadence through seven probes: maximum entry difference {maximum:.2e}")


def check_variable_schedule():
    ratios = (1, 1.5, 2, 1, 1.17, 2)
    a, R = invariants(BASELINE, 1)
    nearby = on_gauge(a, R, 0.53)
    fixed = output_only(joint_density(*model(BASELINE, ratios)))
    varied = output_only(joint_density(*model(nearby, ratios)))
    virtual = output_only(joint_density(*model(nearby, ratios, transfer=1 / 3)))
    assert_allclose(varied, virtual, atol=ATOL, rtol=0)
    distance = 0.5 * np.abs(np.linalg.eigvalsh(fixed - varied)).sum()
    assert distance > 1e-3
    print(f"Varied cadence: physical/virtual agreement and trace distance {distance:.6f}")


def check_gaussian_and_conditioning():
    parameters = (0.25, 0.04, 0.5)
    ratios = (1, 1.5, 2, 1, 1.17, 2)
    for transfer in (None, 0.25):
        inputs = model(parameters, ratios, transfer=transfer)
        joint = joint_density(*inputs)
        covariance = joint_covariance(*inputs)
        assert_allclose(joint, exterior_density(covariance), atol=ATOL, rtol=0)

        means = [inputs[0] * inputs[1]]
        gains = []
        for ratio in ratios:
            a_r, R_r = invariants(parameters, ratio)
            means.append(a_r + R_r * means[-1])
            gains.append(np.sqrt(R_r))
        for row, expected in enumerate(means):
            assert_allclose(covariance[row, row], expected, atol=ATOL, rtol=0)
            for column in range(row + 1, len(means)):
                expected_pair = expected * np.prod(gains[row:column])
                assert_allclose(covariance[row, column], expected_pair, atol=ATOL, rtol=0)

        if transfer is not None:
            B = np.linalg.solve(np.eye(len(covariance)) - covariance, covariance)
            ground = joint[0::2, 0::2]
            excited = joint[1::2, 1::2]
            bound = B[-1, -1].real
            smallest_eigenvalue = np.linalg.eigvalsh(bound * ground - excited).min()
            assert smallest_eigenvalue >= -ATOL
            print(f"Virtual Gaussian mediator: conditional excitation bound {bound:.6f}")


def check_reciprocals():
    for p, s, lam in ((0.16, 0.005, 0.32), (0.24, 0.03, 0.52), (0.37, 0.08, 0.69)):
        reciprocals = []
        for ratio in (1, 1.5, 2):
            a_r, R_r = invariants((p, s, lam), ratio)
            reciprocals.append((1 - R_r) / a_r)
        early, middle, late = reciprocals
        q = np.sqrt(lam)
        known = (middle - late) / (early - middle)
        assert_allclose(known, q / (1 + q**2), atol=1e-11, rtol=0)
        recovered = (1 - np.sqrt(1 - 4 * known**2)) / (2 * known)
        factor = lam / (1 - lam) - lam**1.5 / (1 - lam**1.5)
        assert_allclose(recovered**2, lam, atol=1e-11, rtol=0)
        assert_allclose(factor / (early - middle), p, atol=1e-11, rtol=0)
    print("Three-cadence reciprocal estimator: exact inversion at three sample points")


def occupancy_contrast(R, d, eta):
    """Evaluate the excess mean ratio without subtracting nearly equal means."""
    retention = R + d
    excess = -np.expm1(eta * np.log(retention))
    return d * excess / ((1 - retention) * (1 - R * (1 - excess)))


def check_weak_contrast():
    transfer_derivatives = []
    retention_derivatives = []
    for R in (0.34, 0.47, 0.58):
        for epsilon in (0.02, 0.005, 0.001):
            d = 0.75 * epsilon
            lam = R + d
            parameters = (0.25, d / lam, lam)
            a, _ = invariants(parameters, 1)
            for eta in (1e-4, 0.03, 0.3, 1.0):
                a_r, R_r = invariants(parameters, 1 + eta)
                predicted = occupancy_contrast(R, d, eta)
                assert_allclose(predicted, (a_r / (1 - R_r)) / (a / (1 - R)) - 1,
                                atol=ATOL, rtol=0)
                assert occupancy_contrast(R, 0, eta) == 0
                assert occupancy_contrast(R, d, 0) == 0
                step = 1e-7
                derivative_d = (occupancy_contrast(R, d + step, eta)
                                - occupancy_contrast(R, d - step, eta)) / (2 * step)
                derivative_R = (occupancy_contrast(R + step, d, eta)
                                - occupancy_contrast(R - step, d, eta)) / (2 * step)
                transfer_derivatives.append(derivative_d / eta)
                retention_derivatives.append(abs(derivative_R) / (eta * d))
    assert min(transfer_derivatives) > 0.5
    assert max(transfer_derivatives) < 8
    assert max(retention_derivatives) < 30
    print("Weak timing contrast: both exact cancellations and the scaled sensitivities pass")


def check_weak_transfer_overlap():
    worst = [0.0, 0.0]
    for epsilon in (0.02, 0.01, 0.005, 0.0025):
        a, R = invariants((0.25, 1.5 * epsilon, 0.5), 1)
        nearby = [on_gauge(a, R, 0.5 + sign * 0.1 * epsilon) for sign in (-1, 1)]
        delta_p = abs(nearby[0][0] - nearby[1][0])
        eta_values = (0, 1e-4, 0.02, 0.2, 0.5, 1)
        ratios = tuple(1 + eta for eta in eta_values)
        schedules = [model(parameters, ratios, transfer=0.25)[2] for parameters in nearby]
        for eta, left, right in zip(eta_values, *schedules):
            left_kraus = amplitude_damping_kraus(*left)
            right_kraus = amplitude_damping_kraus(*right)
            kraus_differences = [a_l - a_r for a_l, a_r in zip(left_kraus, right_kraus)]
            difference = sum(change.conj().T @ change for change in kraus_differences) / 2
            assert_allclose(difference, np.diag(np.diag(difference)), atol=ATOL, rtol=0)
            if eta == 0:
                assert_allclose(difference, 0, atol=ATOL, rtol=0)
                continue
            normalization = (eta * delta_p)**2 * np.array([epsilon**3, epsilon**2])
            normed = np.diag(difference) / normalization
            worst = np.maximum(worst, normed)
    assert np.all(worst < [90, 12])
    print(f"Weak-transfer dilation: scaled ground/excited losses at most {worst[0]:.3f}, {worst[1]:.3f}")


def choi_matrix(wait):
    """Return the Choi matrix in input-mode then output-mode order."""
    vectors = [operator.T.flatten() for operator in amplitude_damping_kraus(*wait)]
    return sum(np.outer(vector, vector.conj()) for vector in vectors)


def check_interior_channel_program():
    a, R = invariants(BASELINE, 1)
    minimum = 1.0
    for delta in (0.015, 0.005):
        plus = on_gauge(a, R, 0.5 + delta)
        minus = on_gauge(a, R, 0.5 - delta)
        for eta in (0.05, 0.2, 0.8, 1.0):
            ratios = (1.0, 1 + eta / 2, 1 + eta)
            waits_plus = model(plus, ratios, transfer=1 / 3)[2]
            waits_minus = model(minus, ratios, transfer=1 / 3)[2]
            probability_shift = 8 * delta * eta
            for index, (wait_plus, wait_minus) in enumerate(zip(waits_plus, waits_minus)):
                J_plus, J_minus = choi_matrix(wait_plus), choi_matrix(wait_minus)
                if index == 0:
                    assert_allclose(J_plus, J_minus, atol=ATOL, rtol=0)
                    continue
                midpoint = (J_plus + J_minus) / 2
                extension = (J_plus - J_minus) / (4 * probability_shift)
                first, second = midpoint + extension, midpoint - extension
                for J in (first, second):
                    minimum = min(minimum, np.linalg.eigvalsh(J).min())
                    marginal = np.trace(J.reshape(2, 2, 2, 2), axis1=1, axis2=3)
                    assert_allclose(marginal, np.eye(2), atol=ATOL, rtol=0)
                for sign, target in ((1, J_plus), (-1, J_minus)):
                    weight = 0.5 + sign * probability_shift
                    reconstructed = weight * first + (1 - weight) * second
                    assert_allclose(reconstructed, target, atol=ATOL, rtol=0)
    assert minimum > 0
    print(f"Interior channel program: minimum extended Choi eigenvalue {minimum:.4f}")


if __name__ == "__main__":
    check_equivalent_streams()
    check_variable_schedule()
    check_gaussian_and_conditioning()
    check_reciprocals()
    check_weak_contrast()
    check_weak_transfer_overlap()
    check_interior_channel_program()
