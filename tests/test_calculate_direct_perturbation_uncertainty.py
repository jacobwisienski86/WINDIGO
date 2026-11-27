import numpy as np
import pytest
from unittest.mock import patch

from WINDIGO.post_processing_main_functions import (
    calculate_direct_perturbation_uncertainty,
)


def test_raises_for_nonsquare_covariance_matrix():
    """
    Verify an exception is raised when the covariance matrix
    is not square.
    """

    covariance_matrix = np.array(
        [
            [1.0, 2.0],
            [3.0, 4.0],
            [5.0, 6.0],
        ]
    )

    with pytest.raises(
        Exception,
        match="Invalid covariance matrix shape",
    ):
        calculate_direct_perturbation_uncertainty(
            sens_calculation_method="Forward",
            covariance_matrix=covariance_matrix,
            original_inputs=np.array([1.0, 2.0]),
        )


def test_raises_for_covariance_input_size_mismatch():
    """
    Verify an exception is raised when the covariance matrix
    dimensions do not match the number of unperturbed inputs.
    """

    with pytest.raises(
        Exception,
        match="Invalid data shapes",
    ):
        calculate_direct_perturbation_uncertainty(
            sens_calculation_method="Forward",
            covariance_matrix=np.eye(3),
            original_inputs=np.array([1.0, 2.0]),
        )


def test_raises_for_invalid_sensitivity_method():
    """
    Verify an exception is raised for an unsupported
    sensitivity coefficient method.
    """

    with pytest.raises(
        Exception,
        match="Invalid sensitivity coefficient calculation method",
    ):
        calculate_direct_perturbation_uncertainty(
            sens_calculation_method="Invalid",
            covariance_matrix=np.eye(2),
            original_inputs=np.array([1.0, 2.0]),
        )


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_forward_coefficients"
)
def test_forward_uncertainty_calculation(
    mock_forward_coefficients,
):
    """
    Verify the propagated uncertainty is calculated correctly from the
    sensitivity coefficients and covariance matrix.
    """

    sensitivity_coefficients = np.array([2.0, 3.0])

    mock_forward_coefficients.return_value = sensitivity_coefficients

    covariance_matrix = np.array(
        [
            [4.0, 1.0],
            [1.0, 5.0],
        ]
    )

    result = calculate_direct_perturbation_uncertainty(
        sens_calculation_method="Forward",
        covariance_matrix=covariance_matrix,
        original_inputs=np.array([1.0, 2.0]),
        positive_perturbed_inputs=np.array([1.1, 2.1]),
        positive_perturbed_outputs=np.array([10.0, 11.0]),
        unperturbed_output=9.0,
    )

    expected = np.sqrt(
        sensitivity_coefficients
        @ covariance_matrix
        @ sensitivity_coefficients.T
    )

    assert np.isclose(result, expected)


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_forward_coefficients"
)
def test_forward_coefficients_called_correctly(
    mock_forward_coefficients,
):
    """
    Verify the Forward coefficient calculation helper is used.
    """

    mock_forward_coefficients.return_value = np.array([1.0])

    calculate_direct_perturbation_uncertainty(
        sens_calculation_method="Forward",
        covariance_matrix=np.array([[1.0]]),
        original_inputs=np.array([10.0]),
        positive_perturbed_inputs=np.array([11.0]),
        positive_perturbed_outputs=np.array([101.0]),
        unperturbed_output=100.0,
    )

    mock_forward_coefficients.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_backward_coefficients"
)
def test_backward_coefficients_called_correctly(
    mock_backward_coefficients,
):
    """
    Verify the Backward coefficient calculation helper is used.
    """

    mock_backward_coefficients.return_value = np.array([1.0])

    calculate_direct_perturbation_uncertainty(
        sens_calculation_method="Backward",
        covariance_matrix=np.array([[1.0]]),
        original_inputs=np.array([10.0]),
        negative_perturbed_inputs=np.array([9.0]),
        negative_perturbed_outputs=np.array([99.0]),
        unperturbed_output=100.0,
    )

    mock_backward_coefficients.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_central_coefficients"
)
def test_central_coefficients_called_correctly(
    mock_central_coefficients,
):
    """
    Verify the Central coefficient calculation helper is used.
    """

    mock_central_coefficients.return_value = np.array([1.0])

    calculate_direct_perturbation_uncertainty(
        sens_calculation_method="Central",
        covariance_matrix=np.array([[1.0]]),
        original_inputs=np.array([10.0]),
        positive_perturbed_inputs=np.array([11.0]),
        negative_perturbed_inputs=np.array([9.0]),
        positive_perturbed_outputs=np.array([101.0]),
        negative_perturbed_outputs=np.array([99.0]),
        unperturbed_output=100.0,
    )

    mock_central_coefficients.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions.calculate_uncertainty_error"
)
@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_direct_perturbation_variance_error"
)
@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_absolute_forward_coefficient_errors"
)
@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_forward_coefficients"
)
def test_error_propagation_returns_uncertainty_and_error(
    mock_forward_coefficients,
    mock_coefficient_errors,
    mock_variance_error,
    mock_uncertainty_error,
):
    """
    Verify error propagation returns both the uncertainty and
    uncertainty error when requested.
    """

    mock_forward_coefficients.return_value = np.array([2.0])
    mock_coefficient_errors.return_value = np.array([0.1])

    mock_variance_error.return_value = 5.0
    mock_uncertainty_error.return_value = 0.25

    uncertainty, uncertainty_error = (
        calculate_direct_perturbation_uncertainty(
            sens_calculation_method="Forward",
            covariance_matrix=np.array([[4.0]]),
            original_inputs=np.array([1.0]),
            positive_perturbed_inputs=np.array([2.0]),
            positive_perturbed_outputs=np.array([10.0]),
            unperturbed_output=9.0,
            error_propagation_flag=True,
            unperturbed_output_error=0.1,
            positive_perturbed_output_errors=np.array([0.2]),
        )
    )

    assert np.isclose(uncertainty, 4.0)
    assert uncertainty_error == 0.25

    mock_variance_error.assert_called_once()
    mock_uncertainty_error.assert_called_once()


@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_relative_central_coefficient_errors"
)
@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_direct_perturbation_variance_error"
)
@patch(
    "WINDIGO.post_processing_main_functions.calculate_uncertainty_error"
)
@patch(
    "WINDIGO.post_processing_main_functions."
    "calculate_central_coefficients"
)
def test_relative_central_error_propagation_path(
    mock_central_coefficients,
    mock_uncertainty_error,
    mock_variance_error,
    mock_relative_errors,
):
    """
    Verify the relative Central error propagation workflow uses the
    corresponding helper function chain.
    """

    mock_central_coefficients.return_value = np.array([1.0])
    mock_relative_errors.return_value = np.array([0.1])

    mock_variance_error.return_value = 0.5
    mock_uncertainty_error.return_value = 0.05

    _, uncertainty_error = (
        calculate_direct_perturbation_uncertainty(
            sens_calculation_method="Central",
            relative_flag=True,
            covariance_matrix=np.array([[1.0]]),
            original_inputs=np.array([1.0]),
            positive_perturbed_inputs=np.array([1.1]),
            negative_perturbed_inputs=np.array([0.9]),
            positive_perturbed_outputs=np.array([2.0]),
            negative_perturbed_outputs=np.array([1.8]),
            unperturbed_output=1.9,
            error_propagation_flag=True,
            unperturbed_output_error=0.01,
            positive_perturbed_output_errors=np.array([0.01]),
            negative_perturbed_output_errors=np.array([0.01]),
        )
    )

    mock_relative_errors.assert_called_once()
    mock_variance_error.assert_called_once()
    mock_uncertainty_error.assert_called_once()

    assert uncertainty_error == 0.05