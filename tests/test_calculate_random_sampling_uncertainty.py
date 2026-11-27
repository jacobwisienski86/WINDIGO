import numpy as np
from unittest.mock import patch

from WINDIGO.post_processing_main_functions import (
    calculate_random_sampling_uncertainty,
)


def test_random_sampling_uncertainty_analytical_solution():
    """
    Verify the sample standard deviation is calculated correctly.
    """

    perturbed_outputs = np.array([8.0, 10.0, 12.0])

    result = calculate_random_sampling_uncertainty(
        perturbed_outputs=perturbed_outputs
    )

    mean_output = np.mean(perturbed_outputs)

    expected = np.sqrt(
        np.sum((perturbed_outputs - mean_output) ** 2)
        / (len(perturbed_outputs) - 1)
    )

    assert np.isclose(result, expected)


def test_accepts_python_list_inputs():
    """
    Verify list inputs are automatically converted to ndarrays.
    """

    result = calculate_random_sampling_uncertainty(
        perturbed_outputs=[8.0, 10.0, 12.0]
    )

    assert np.isclose(result, 2.0)


def test_zero_uncertainty_for_identical_outputs():
    """
    Verify identical outputs produce zero uncertainty.
    """

    result = calculate_random_sampling_uncertainty(
        perturbed_outputs=np.array([5.0, 5.0, 5.0])
    )

    assert result == 0.0


def test_invariant_to_output_order():
    """
    Verify reordering outputs does not change the uncertainty.
    """

    result_1 = calculate_random_sampling_uncertainty(
        perturbed_outputs=np.array([8.0, 10.0, 12.0])
    )

    result_2 = calculate_random_sampling_uncertainty(
        perturbed_outputs=np.array([12.0, 8.0, 10.0])
    )

    assert np.isclose(result_1, result_2)


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_random_sampling_variance_mc_error"
)
@patch(
    "WINDIGO.post_processing_main_functions.calculate_uncertainty_error"
)
def test_mc_error_propagation_returns_uncertainty_and_error(
    mock_uncertainty_error,
    mock_variance_error,
):
    """
    Verify Monte Carlo error propagation path.
    """

    mock_variance_error.return_value = 8.0
    mock_uncertainty_error.return_value = 0.5

    uncertainty, uncertainty_error = (
        calculate_random_sampling_uncertainty(
            perturbed_outputs=np.array([8.0, 10.0, 12.0]),
            error_propagation_flag=True,
            error_propagation_type="MC",
            perturbed_output_errors=np.array([0.1, 0.1, 0.1]),
        )
    )

    assert np.isclose(uncertainty, 2.0)
    assert uncertainty_error == 0.5

    mock_variance_error.assert_called_once()
    mock_uncertainty_error.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_random_sampling_uncertainty_finite_sampling_error"
)
def test_finite_sampling_error_propagation_returns_uncertainty_and_error(
    mock_finite_sampling_error,
):
    """
    Verify finite sampling error propagation path.
    """

    mock_finite_sampling_error.return_value = 0.25

    uncertainty, uncertainty_error = (
        calculate_random_sampling_uncertainty(
            perturbed_outputs=np.array([8.0, 10.0, 12.0]),
            error_propagation_flag=True,
            error_propagation_type="Finite Sampling",
        )
    )

    assert np.isclose(uncertainty, 2.0)
    assert uncertainty_error == 0.25

    mock_finite_sampling_error.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_random_sampling_variance_mc_error"
)
def test_mc_error_helper_receives_expected_arguments(
    mock_variance_error,
):
    """
    Verify correct arguments are passed to the MC variance helper.
    """

    mock_variance_error.return_value = 1.0

    with patch(
        "WINDIGO.post_processing_main_functions."
        "calculate_uncertainty_error",
        return_value=0.1,
    ):
        calculate_random_sampling_uncertainty(
            perturbed_outputs=np.array([8.0, 10.0, 12.0]),
            error_propagation_flag=True,
            error_propagation_type="MC",
            perturbed_output_errors=np.array([0.1, 0.2, 0.3]),
        )

    _, kwargs = mock_variance_error.call_args

    assert np.isclose(kwargs["mean_output"], 10.0)

    np.testing.assert_allclose(
        kwargs["perturbed_outputs"],
        np.array([8.0, 10.0, 12.0]),
    )

    np.testing.assert_allclose(
        kwargs["perturbed_output_errors"],
        np.array([0.1, 0.2, 0.3]),
    )


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_random_sampling_uncertainty_finite_sampling_error"
)
def test_finite_sampling_helper_receives_expected_arguments(
    mock_finite_sampling_error,
):
    """
    Verify correct arguments are passed to the finite-sampling helper.
    """

    mock_finite_sampling_error.return_value = 0.25

    calculate_random_sampling_uncertainty(
        perturbed_outputs=np.array([8.0, 10.0, 12.0]),
        error_propagation_flag=True,
        error_propagation_type="Finite Sampling",
    )

    _, kwargs = mock_finite_sampling_error.call_args

    assert np.isclose(kwargs["propagated_uncertainty"], 2.0)

    np.testing.assert_allclose(
        kwargs["perturbed_outputs"],
        np.array([8.0, 10.0, 12.0]),
    )