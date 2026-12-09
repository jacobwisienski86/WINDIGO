import numpy as np

from WINDIGO.post_processing_internal_functions import (
    calculate_random_sampling_variance_mc_error,
)


def test_identical_outputs_return_zero():
    """
    Verify that zero deviation from the mean produces zero variance error.
    """

    result = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=np.array([5.0, 5.0, 5.0]),
        mean_output=5.0,
        perturbed_output_errors=np.array([0.1, 0.2, 0.3]),
    )

    assert result == 0.0


def test_zero_output_errors_return_zero():
    """
    Verify that zero output uncertainties produce zero variance error.
    """

    result = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=np.array([4.0, 5.0, 6.0]),
        mean_output=5.0,
        perturbed_output_errors=np.array([0.0, 0.0, 0.0]),
    )

    assert result == 0.0


def test_two_sample_analytical_solution():
    """
    Verify the exact analytical solution for a simple two-sample case.
    """

    perturbed_outputs = np.array([8.0, 12.0])
    mean_output = 10.0
    perturbed_output_errors = np.array([0.5, 0.5])

    result = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=perturbed_outputs,
        mean_output=mean_output,
        perturbed_output_errors=perturbed_output_errors,
    )

    sum_term = (
        (8.0 - mean_output) ** 2 * 0.5**2
        + (12.0 - mean_output) ** 2 * 0.5**2
    )

    expected = 2.0 * np.sqrt(sum_term)

    assert np.isclose(result, expected)


def test_three_sample_analytical_solution():
    """
    Verify the exact analytical solution for a three-sample case.
    """

    perturbed_outputs = np.array([9.0, 10.0, 13.0])
    mean_output = 10.0
    perturbed_output_errors = np.array([0.2, 0.5, 0.4])

    result = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=perturbed_outputs,
        mean_output=mean_output,
        perturbed_output_errors=perturbed_output_errors,
    )

    sum_term = (
        (9.0 - mean_output) ** 2 * 0.2**2
        + (10.0 - mean_output) ** 2 * 0.5**2
        + (13.0 - mean_output) ** 2 * 0.4**2
    )

    expected = 2.0 / (3 - 1) * np.sqrt(sum_term)

    assert np.isclose(result, expected)


def test_result_is_independent_of_sample_order():
    """
    Verify that reordering outputs and their associated errors
    does not change the result.
    """

    outputs_1 = np.array([8.0, 10.0, 12.0])
    errors_1 = np.array([0.1, 0.2, 0.3])

    outputs_2 = np.array([12.0, 8.0, 10.0])
    errors_2 = np.array([0.3, 0.1, 0.2])

    result_1 = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=outputs_1,
        mean_output=10.0,
        perturbed_output_errors=errors_1,
    )

    result_2 = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=outputs_2,
        mean_output=10.0,
        perturbed_output_errors=errors_2,
    )

    assert np.isclose(result_1, result_2)


def test_error_scales_linearly_with_output_uncertainties():
    """
    Verify that doubling all output uncertainties doubles
    the variance error.
    """

    outputs = np.array([8.0, 10.0, 12.0])

    result_1 = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=outputs,
        mean_output=10.0,
        perturbed_output_errors=np.array([0.1, 0.2, 0.3]),
    )

    result_2 = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=outputs,
        mean_output=10.0,
        perturbed_output_errors=np.array([0.2, 0.4, 0.6]),
    )

    assert np.isclose(result_2, 2.0 * result_1)


def test_single_nonzero_contribution():
    """
    Verify behavior when only one sample contributes to the sum term.
    """

    perturbed_outputs = np.array([10.0, 10.0, 13.0])
    mean_output = 10.0
    perturbed_output_errors = np.array([1.0, 1.0, 0.5])

    result = calculate_random_sampling_variance_mc_error(
        perturbed_outputs=perturbed_outputs,
        mean_output=mean_output,
        perturbed_output_errors=perturbed_output_errors,
    )

    sum_term = (13.0 - mean_output) ** 2 * 0.5**2

    expected = 2.0 / (3 - 1) * np.sqrt(sum_term)

    assert np.isclose(result, expected)