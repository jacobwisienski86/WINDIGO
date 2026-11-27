import numpy as np

from WINDIGO.post_processing_internal_functions import (
    calculate_random_sampling_uncertainty_finite_sampling_error,
)


def test_two_sample_analytical_solution():
    """
    Verify the analytical solution for the smallest valid sample count.
    """

    propagated_uncertainty = 10.0
    perturbed_outputs = np.array([5.0, 7.0])

    result = calculate_random_sampling_uncertainty_finite_sampling_error(
        propagated_uncertainty=propagated_uncertainty,
        perturbed_outputs=perturbed_outputs,
    )

    expected = (
        propagated_uncertainty
        / np.sqrt(2 * (len(perturbed_outputs) - 1))
    )

    assert np.isclose(result, expected)


def test_multiple_sample_analytical_solution():
    """
    Verify the analytical solution for a larger sample set.
    """

    propagated_uncertainty = 12.0
    perturbed_outputs = np.array([1.0, 2.0, 3.0, 4.0, 5.0])

    result = calculate_random_sampling_uncertainty_finite_sampling_error(
        propagated_uncertainty=propagated_uncertainty,
        perturbed_outputs=perturbed_outputs,
    )

    expected = (
        propagated_uncertainty
        / np.sqrt(2 * (len(perturbed_outputs) - 1))
    )

    assert np.isclose(result, expected)


def test_zero_propagated_uncertainty_returns_zero():
    """
    Verify that zero propagated uncertainty produces
    zero finite-sampling error.
    """

    result = calculate_random_sampling_uncertainty_finite_sampling_error(
        propagated_uncertainty=0.0,
        perturbed_outputs=np.array([1.0, 2.0, 3.0]),
    )

    assert result == 0.0


def test_error_scales_linearly_with_propagated_uncertainty():
    """
    Verify that doubling the propagated uncertainty doubles
    the finite-sampling error.
    """

    perturbed_outputs = np.array([1.0, 2.0, 3.0, 4.0])

    result_1 = calculate_random_sampling_uncertainty_finite_sampling_error(
        propagated_uncertainty=5.0,
        perturbed_outputs=perturbed_outputs,
    )

    result_2 = calculate_random_sampling_uncertainty_finite_sampling_error(
        propagated_uncertainty=10.0,
        perturbed_outputs=perturbed_outputs,
    )

    assert np.isclose(result_2, 2.0 * result_1)


def test_error_decreases_with_increasing_sample_count():
    """
    Verify that increasing the number of random samples
    decreases the finite-sampling error.
    """

    propagated_uncertainty = 10.0

    result_small = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array([1.0, 2.0]),
        )
    )

    result_large = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array(
                [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
            ),
        )
    )

    assert result_large < result_small


def test_output_values_do_not_affect_result():
    """
    Verify that only the number of samples matters, not the
    numerical values of those samples.
    """

    propagated_uncertainty = 10.0

    result_1 = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array([1.0, 2.0, 3.0]),
        )
    )

    result_2 = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array([100.0, -50.0, 999.0]),
        )
    )

    assert np.isclose(result_1, result_2)


def test_expected_scaling_between_sample_sizes():
    """
    Verify exact scaling with sample count predicted by the
    finite-sampling formula.
    """

    propagated_uncertainty = 10.0

    result_n3 = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array([1.0, 2.0, 3.0]),
        )
    )

    result_n9 = (
        calculate_random_sampling_uncertainty_finite_sampling_error(
            propagated_uncertainty=propagated_uncertainty,
            perturbed_outputs=np.array(
                [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0]
            ),
        )
    )

    expected_ratio = np.sqrt((9 - 1) / (3 - 1))

    assert np.isclose(result_n3 / result_n9, expected_ratio)