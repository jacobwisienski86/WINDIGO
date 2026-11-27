import numpy as np
import pytest

from WINDIGO.post_processing_internal_functions import (
    calculate_direct_perturbation_variance_error,
)


def test_forward_absolute_single_coefficient():
    """
    Verify analytical solution for the simplest forward-absolute case.
    """

    sensitivity_coefficients = np.array([2.0])
    coefficient_errors = np.array([0.1])
    covariance_matrix = np.array([[3.0]])

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Forward",
        relative_flag=False,
        original_inputs=np.array([10.0]),
        positive_perturbed_inputs=np.array([11.0]),
        unperturbed_output=100.0,
        positive_perturbed_outputs=np.array([110.0]),
        unperturbed_output_error=1.0,
    )

    xi = 2.0 * sensitivity_coefficients[0] * covariance_matrix[0, 0]

    expected = np.sqrt(xi**2 * coefficient_errors[0]**2)

    assert np.isclose(result, expected)


def test_backward_absolute_single_coefficient():
    """
    Verify analytical solution for the simplest backward-absolute case.
    """

    sensitivity_coefficients = np.array([2.0])
    coefficient_errors = np.array([0.1])
    covariance_matrix = np.array([[4.0]])

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Backward",
        relative_flag=False,
        original_inputs=np.array([10.0]),
        negative_perturbed_inputs=np.array([9.0]),
        unperturbed_output=100.0,
        negative_perturbed_outputs=np.array([95.0]),
        unperturbed_output_error=1.0,
    )

    xi = 2.0 * sensitivity_coefficients[0] * covariance_matrix[0, 0]

    expected = np.sqrt(xi**2 * coefficient_errors[0]**2)

    assert np.isclose(result, expected)


def test_central_absolute_single_coefficient():
    """
    Verify analytical solution for the simplest central-absolute case.
    """

    sensitivity_coefficients = np.array([2.0])
    coefficient_errors = np.array([0.1])
    covariance_matrix = np.array([[3.0]])

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Central",
        relative_flag=False,
        positive_perturbed_inputs=np.array([11.0]),
        negative_perturbed_inputs=np.array([9.0]),
    )

    xi = 2.0 * sensitivity_coefficients[0] * covariance_matrix[0, 0]

    expected = np.sqrt(xi**2 * coefficient_errors[0]**2)

    assert np.isclose(result, expected)


def test_forward_absolute_uses_individual_coefficient_errors():
    """
    Verify that coefficient_errors[kk] is used rather than a scalar
    coefficient error.
    """

    sensitivity_coefficients = np.array([1.0, 1.0])
    coefficient_errors = np.array([0.1, 0.5])

    covariance_matrix = np.eye(2)

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Forward",
        relative_flag=False,
        original_inputs=np.array([1.0, 1.0]),
        positive_perturbed_inputs=np.array([2.0, 2.0]),
        unperturbed_output=10.0,
        positive_perturbed_outputs=np.array([12.0, 13.0]),
        unperturbed_output_error=0.0,
    )

    xi_0 = 2.0
    xi_1 = 2.0

    expected = np.sqrt(
        xi_0**2 * coefficient_errors[0]**2
        + xi_1**2 * coefficient_errors[1]**2
    )

    assert np.isclose(result, expected)


def test_forward_absolute_includes_cross_term():
    """
    Verify the forward-absolute branch correctly includes a pairwise
    covariance contribution.
    """

    sensitivity_coefficients = np.array([1.0, 2.0])
    coefficient_errors = np.array([0.1, 0.2])

    covariance_matrix = np.array(
        [
            [1.0, 0.5],
            [0.5, 3.0],
        ]
    )

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Forward",
        relative_flag=False,
        original_inputs=np.array([10.0, 20.0]),
        positive_perturbed_inputs=np.array([11.0, 21.0]),
        unperturbed_output=100.0,
        positive_perturbed_outputs=np.array([101.0, 102.0]),
        unperturbed_output_error=2.0,
    )

    xi_0 = 2.0 * (
        sensitivity_coefficients[0] * covariance_matrix[0, 0]
        + sensitivity_coefficients[1] * covariance_matrix[0, 1]
    )

    xi_1 = 2.0 * (
        sensitivity_coefficients[0] * covariance_matrix[1, 0]
        + sensitivity_coefficients[1] * covariance_matrix[1, 1]
    )

    expected_squared = (
        xi_0**2 * coefficient_errors[0]**2
        + xi_1**2 * coefficient_errors[1]**2
        + 2.0 * xi_0 * xi_1 * 2.0**2
    )

    expected = np.sqrt(expected_squared)

    assert np.isclose(result, expected)


def test_relative_forward_cross_terms_vanish_when_output_error_is_zero():
    """
    Relative formulations should reduce to only the coefficient-error
    contributions when unperturbed_output_error is zero.
    """

    sensitivity_coefficients = np.array([1.0, 2.0])
    coefficient_errors = np.array([0.1, 0.2])

    covariance_matrix = np.array(
        [
            [1.0, 0.5],
            [0.5, 1.0],
        ]
    )

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=sensitivity_coefficients,
        coefficient_errors=coefficient_errors,
        covariance_matrix=covariance_matrix,
        sens_calculation_method="Forward",
        relative_flag=True,
        original_inputs=np.array([10.0, 20.0]),
        positive_perturbed_inputs=np.array([11.0, 21.0]),
        unperturbed_output=100.0,
        positive_perturbed_outputs=np.array([105.0, 110.0]),
        unperturbed_output_error=0.0,
    )

    xi_0 = 2.0 * (
        sensitivity_coefficients[0] * covariance_matrix[0, 0]
        + sensitivity_coefficients[1] * covariance_matrix[0, 1]
    )

    xi_1 = 2.0 * (
        sensitivity_coefficients[0] * covariance_matrix[1, 0]
        + sensitivity_coefficients[1] * covariance_matrix[1, 1]
    )

    expected = np.sqrt(
        xi_0**2 * coefficient_errors[0]**2
        + xi_1**2 * coefficient_errors[1]**2
    )

    assert np.isclose(result, expected)


@pytest.mark.parametrize(
    ("method", "relative_flag"),
    [
        ("Forward", False),
        ("Forward", True),
        ("Backward", False),
        ("Backward", True),
        ("Central", False),
        ("Central", True),
    ],
)
def test_zero_covariance_returns_zero(method, relative_flag):
    """
    Zero covariance matrix should produce zero variance error
    regardless of solution branch.
    """

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=np.array([1.0, 2.0, 3.0]),
        coefficient_errors=np.array([0.1, 0.1, 0.1]),
        covariance_matrix=np.zeros((3, 3)),
        sens_calculation_method=method,
        relative_flag=relative_flag,
        original_inputs=np.array([1.0, 1.0, 1.0]),
        positive_perturbed_inputs=np.array([2.0, 2.0, 2.0]),
        negative_perturbed_inputs=np.array([0.5, 0.5, 0.5]),
        unperturbed_output=10.0,
        positive_perturbed_outputs=np.array([11.0, 12.0, 13.0]),
        negative_perturbed_outputs=np.array([9.0, 8.0, 7.0]),
        unperturbed_output_error=1.0,
    )

    assert result == 0.0


def test_invalid_method_returns_zero():
    """
    Current implementation returns zero for an unsupported
    sensitivity method.
    """

    result = calculate_direct_perturbation_variance_error(
        sensitivity_coefficients=np.array([1.0]),
        coefficient_errors=np.array([0.1]),
        covariance_matrix=np.array([[1.0]]),
        sens_calculation_method="Invalid",
        relative_flag=False,
    )

    assert result == 0.0