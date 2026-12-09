# Functions adding data post-processing capabilities
# within WINDIGO.

import numpy as np
from .post_processing_internal_functions import (
    check_input_types,
    calculate_forward_coefficients,
    calculate_backward_coefficients,
    calculate_central_coefficients,
    convert_per_lethargy,
    plot_relative_sens,
    calculate_relative_forward_coefficient_errors,
    calculate_relative_backward_coefficient_errors,
    calculate_relative_central_coefficient_errors,
    calculate_absolute_forward_coefficient_errors,
    calculate_absolute_backward_coefficient_errors,
    calculate_absolute_central_coefficient_errors,
    calculate_direct_perturbation_variance_error,
    calculate_random_sampling_variance_mc_error,
    calculate_random_sampling_uncertainty_finite_sampling_error,
    calculate_uncertainty_error,
)


def generate_relative_sensitivity_plot(
    energy_grid_MeV,
    sens_calculation_method,
    unperturbed_output,
    original_inputs,
    positive_perturbed_outputs=None,
    negative_perturbed_outputs=None,
    positive_perturbed_inputs=None,
    negative_perturbed_inputs=None,
    error_propagation_flag=False,
    unperturbed_output_error=None,
    positive_perturbed_output_errors=None,
    negative_perturbed_output_errors=None
):
    """
    Generates a relative sensitivity per lethargy width 
    plot of the outputs with respect to incident neutron
    energy.

    Parameters
    ----------
    energy_grid_MeV : list or ndarray
        Grid defining the energy bounds used to perturb inputs
        in MeV

    sens_calculation_method : str
        Desired method used to calculate sensitivity coefficients.
        Options: Forward, Backward, Central

    unperturbed_output : float
        Output from a simulation that used unperturbed inputs. This
        is the reference value that perturbed outputs deviate from.

    original_inputs : list or ndarray
        Unperturbed inputs used to obtain the unperturbed simulation
        output(s) of interest.

    positive_perturbed_outputs : list or ndarray, optional
        Outputs from simulations that utilized positively-perturbed 
        inputs. Required for Forward and Central sensitivity coefficient
        calculations.
        Default is None.

    negative_perturbed_outputs : list or ndarray, optional
        Outputs from simulations that utilized negatively-perturbed 
        inputs. Required for Backward and Central sensitivity coefficient
        calculations.
        Default is None.   

    positive_perturbed_inputs : list or ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs. Required for the Forward and 
        Central sensitivity coefficient calculations.
        Default is None.

    negative_perturbed_inputs : list or ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs. Required for the Backward and 
        Central sensitivity coefficient calculations.
        Default is None.      

    error_propagation_flag : bool, optional
        Flag to determine if first-order error propagation to obtain the uncertainty 
        of the calculated relative sensitivities. 
        Default is False.
    
    unperturbed_output_error : float, optional
        Error of the output parameter calculated using unperturbed inputs.
        Default is None.

    positive_perturbed_output_errors : list or ndarray, optional
        Errors of the output parameters calculated using positively-perturbed
        inputs.
        Default is None.

    negative_perturbed_output_errors : list or ndarray, optional
        Errors of the output parameters calculated using negatively-perturbed
        inputs.
        Default is None.

    """

    # Ensure that parameters are ndarrays as necessary

    if positive_perturbed_outputs is None:
        positive_perturbed_outputs = []
    if negative_perturbed_outputs is None:
        negative_perturbed_outputs = []
    if positive_perturbed_inputs is None:
        positive_perturbed_inputs = []
    if negative_perturbed_inputs is None:
        negative_perturbed_inputs = []
    if positive_perturbed_output_errors is None:
        positive_perturbed_output_errors = []
    if negative_perturbed_output_errors is None:
        negative_perturbed_output_errors = []

    inputs = [
        energy_grid_MeV,
        original_inputs,
        positive_perturbed_outputs,
        negative_perturbed_outputs,
        positive_perturbed_inputs,
        negative_perturbed_inputs,
        positive_perturbed_output_errors,
        negative_perturbed_output_errors
    ]

    modified_inputs = check_input_types(inputs=inputs)

    energy_grid_MeV = modified_inputs[0]
    original_inputs = modified_inputs[1]
    positive_perturbed_outputs = modified_inputs[2]
    negative_perturbed_outputs = modified_inputs[3]
    positive_perturbed_inputs = modified_inputs[4]
    negative_perturbed_inputs = modified_inputs[5]
    positive_perturbed_output_errors = modified_inputs[6]
    negative_perturbed_output_errors = modified_inputs[7]

    # Check that a correct sensitivity coefficient calculation method has been input

    if (
        (sens_calculation_method != 'Forward')
        and (sens_calculation_method != 'Backward')
        and (sens_calculation_method != 'Central')
    ):
        raise Exception('Invalid sensitivity coefficient calculation method')

    # Set a flag to indicate that relative sensitivity coefficients are being calculated

    relative_flag = True

    # Calculate the relative sensitivity coefficients and their associated errors if desired
    # Forward Differing Method

    if sens_calculation_method == 'Forward':
        relative_sens_coefficients = calculate_forward_coefficients(
            positive_perturbed_outputs=positive_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            positive_perturbed_inputs=positive_perturbed_inputs,
            original_inputs=original_inputs,
            relative_flag=relative_flag,
        )

        if error_propagation_flag:
            relative_coefficient_errors = calculate_relative_forward_coefficient_errors(
                original_inputs=original_inputs,
                positive_perturbed_inputs=positive_perturbed_inputs,
                unperturbed_output=unperturbed_output,
                positive_perturbed_outputs=positive_perturbed_outputs,
                unperturbed_output_error=unperturbed_output_error,
                positive_perturbed_output_errors=positive_perturbed_output_errors
            )

    # Backward Differencing Method

    elif sens_calculation_method == 'Backward':
        relative_sens_coefficients = calculate_backward_coefficients(
            negative_perturbed_outputs=negative_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            negative_perturbed_inputs=negative_perturbed_inputs,
            original_inputs=original_inputs,
            relative_flag=relative_flag,
        )

        if error_propagation_flag:
            relative_coefficient_errors = calculate_relative_backward_coefficient_errors(
                original_inputs=original_inputs,
                negative_perturbed_inputs=negative_perturbed_inputs,
                unperturbed_output=unperturbed_output,
                negative_perturbed_outputs=negative_perturbed_outputs,
                unperturbed_output_error=unperturbed_output_error,
                negative_perturbed_output_errors=negative_perturbed_output_errors
            )

    # Central Differencing Method

    elif sens_calculation_method == 'Central':
        relative_sens_coefficients = calculate_central_coefficients(
            positive_perturbed_outputs=positive_perturbed_outputs,
            negative_perturbed_outputs=negative_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            original_inputs=original_inputs,
            positive_perturbed_inputs=positive_perturbed_inputs,
            negative_perturbed_inputs=negative_perturbed_inputs,
            relative_flag=relative_flag,
        )

        if error_propagation_flag:
            relative_coefficient_errors = calculate_relative_central_coefficient_errors(
                original_inputs=original_inputs,
                positive_perturbed_inputs=positive_perturbed_inputs,
                negative_perturbed_inputs=negative_perturbed_inputs,
                unperturbed_output=unperturbed_output,
                positive_perturbed_outputs=positive_perturbed_outputs,
                negative_perturbed_outputs=negative_perturbed_outputs,
                unperturbed_output_error=unperturbed_output_error,
                positive_perturbed_output_errors=positive_perturbed_output_errors,
                negative_perturbed_output_errors=negative_perturbed_output_errors
            )

    # Calculate the relative sensitivity per lethargy width

    relative_sens_per_lethargy = convert_per_lethargy(
        relative_parameters=relative_sens_coefficients,
        energy_grid_MeV=energy_grid_MeV,
    )

    # Optionally calculate the relative sensitivity errors per lethargy width

    if error_propagation_flag:
        relative_sens_error_per_lethargy = convert_per_lethargy(
            relative_parameters=relative_coefficient_errors,
            energy_grid_MeV=energy_grid_MeV
        )
    else:
        relative_sens_error_per_lethargy=None

    # Generate the relative sensitivity plot with potential additional error bars

    plot_relative_sens(
        relative_sens_per_lethargy=relative_sens_per_lethargy,
        energy_grid_MeV=energy_grid_MeV,
        error_propagation_flag=error_propagation_flag,
        relative_sens_error_per_lethargy=relative_sens_error_per_lethargy
    )


def calculate_direct_perturbation_uncertainty(
    sens_calculation_method,
    covariance_matrix,
    relative_flag=False,
    unperturbed_output=None,
    original_inputs=None,
    positive_perturbed_outputs=None,
    negative_perturbed_outputs=None,
    positive_perturbed_inputs=None,
    negative_perturbed_inputs=None,
    error_propagation_flag=False,
    unperturbed_output_error=None,
    positive_perturbed_output_errors=None,
    negative_perturbed_output_errors=None,
):
    """
    Calculates the propagated uncertainty from direct perturbation method
    outputs and an inputted covariance matrix using the Sandwich Rule.

    Parameters
    ----------
    sens_calculation_method : str
        Desired method used to calculate sensitivity coefficients.
        Options: Forward, Backward, Central

    covariance_matrix : list or ndarray
        Matrix representing the covariances between the original inputs
        that are subsequently altered as part of the direct perturbation
        uncertainty quantification procedure.

    relative_flag : bool
        Flag used to determine whether the sensitivity coefficients will be in
        their absolute or relative forms.

    unperturbed_output : float, optional
        Output from a simulation that used unperturbed inputs. This is the
        reference value that perturbed outputs deviate from. Required for
        Forward and Backward sensitivity coefficient calculations.
        Default is None.

    original_inputs : list or ndarray, optional
        Unperturbed inputs used to obtain the unperturbed simulation
        output(s) of interest. Required for Forward and Backward sensitivity
        coefficient calculations.
        Default is None.

    positive_perturbed_outputs : list or ndarray, optional
        Outputs from simulations that utilized positively-perturbed
        inputs. Required for Forward and Central sensitivity coefficient
        calculations.
        Default is None.

    negative_perturbed_outputs : list or ndarray, optional
        Outputs from simulations that utilized negatively-perturbed
        inputs. Required for Backward and Central sensitivity coefficient
        calculations.
        Default is None.

    positive_perturbed_inputs : list or ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs. Required for the Forward and Central
        sensitivity coefficient calculations.
        Default is None.

    negative_perturbed_inputs : list or ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs. Required for the Backward and Central
        sensitivity coefficient calculations.
        Default is None.

    error_propagation_flag : bool, optional
        Flag to determine if first-order error propagation to obtain the
        uncertainty of the calculated direct perturbation uncertainty.
        Default is False.

    unperturbed_output_error : float, optional
        Error of the output parameter calculated using unperturbed inputs.
        Default is None.

    positive_perturbed_output_errors : list or ndarray
        Errors of the output parameters calculated using positively-
        perturbed inputs.
        Default is None.

    negative_perturbed_output_errors : list or ndarray
        Errors of the output parameters calculated using negatively-
        perturbed inputs.
        Default is None.

    Returns
    -------
    propagated_uncertainty : float
        Calculated uncertainty of the outputs due to the uncertainties
        of the inputs from the inputted covariance matrix.

    uncertainty_error : float, optional
        Propagated error associated with propagated_uncertainty calculated
        using a simple first-order error propagation scheme.
    """

    # Adjust inputs to blank lists as needed

    if positive_perturbed_outputs is None:
        positive_perturbed_outputs = []

    if negative_perturbed_outputs is None:
        negative_perturbed_outputs = []

    if positive_perturbed_inputs is None:
        positive_perturbed_inputs = []

    if negative_perturbed_inputs is None:
        negative_perturbed_inputs = []

    if unperturbed_output_error is None:
        unperturbed_output_error = []

    if positive_perturbed_output_errors is None:
        positive_perturbed_output_errors = []

    if negative_perturbed_output_errors is None:
        negative_perturbed_output_errors = []

    # Convert given inputs to ndarrays as necessary

    inputs = [
        positive_perturbed_outputs,
        negative_perturbed_outputs,
        covariance_matrix,
        positive_perturbed_inputs,
        negative_perturbed_inputs,
        positive_perturbed_output_errors,
        negative_perturbed_output_errors,
    ]

    modified_inputs = check_input_types(inputs)

    positive_perturbed_outputs = modified_inputs[0]
    negative_perturbed_outputs = modified_inputs[1]
    covariance_matrix = modified_inputs[2]
    positive_perturbed_inputs = modified_inputs[3]
    negative_perturbed_inputs = modified_inputs[4]
    positive_perturbed_output_errors = modified_inputs[5]
    negative_perturbed_output_errors = modified_inputs[6]

    # Check that the inputted covariance matrix is square

    if np.shape(covariance_matrix)[0] != np.shape(covariance_matrix)[1]:
        raise Exception(
            "Invalid covariance matrix shape. A square matrix is required."
        )

    # Check that the length of the sensitivity array is the same as the
    # number of rows/columns in the covariance matrix

    if np.shape(covariance_matrix)[0] != len(original_inputs):
        raise Exception(
            "Invalid data shapes. The number of rows/columns in "
            "the covariance matrix must be the same as the length "
            "of the unperturbed inputs array."
        )

    # Set a default value for the sensitivity coefficient errors

    coefficient_errors = None

    # Calculate the as-requested absolute sensitivity coefficients
    # and their associated errors

    # Forward Sensitivity Coefficients

    if sens_calculation_method == "Forward":

        if (
            len(positive_perturbed_outputs) != len(original_inputs)
            or len(positive_perturbed_inputs) != len(original_inputs)
        ):
            raise Exception(
                "Invalid data shapes. All inputs and outputs arrays "
                "must have the same length"
            )

        sensitivity_coefficients = calculate_forward_coefficients(
            positive_perturbed_outputs=positive_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            positive_perturbed_inputs=positive_perturbed_inputs,
            original_inputs=original_inputs,
            relative_flag=relative_flag,
        )

        # Forward Sensitivity Coefficient Uncertainty Propagation

        if error_propagation_flag:

            if relative_flag:
                coefficient_errors = (
                    calculate_relative_forward_coefficient_errors(
                        original_inputs=original_inputs,
                        positive_perturbed_inputs=(
                            positive_perturbed_inputs
                        ),
                        unperturbed_output=unperturbed_output,
                        positive_perturbed_outputs=(
                            positive_perturbed_outputs
                        ),
                        unperturbed_output_error=(
                            unperturbed_output_error
                        ),
                        positive_perturbed_output_errors=(
                            positive_perturbed_output_errors
                        ),
                    )
                )
            else:
                coefficient_errors = (
                    calculate_absolute_forward_coefficient_errors(
                        original_inputs=original_inputs,
                        positive_perturbed_inputs=(
                            positive_perturbed_inputs
                        ),
                        unperturbed_output_error=(
                            unperturbed_output_error
                        ),
                        positive_perturbed_output_errors=(
                            positive_perturbed_output_errors
                        ),
                    )
                )

    # Backward Sensitivity Coefficients

    elif sens_calculation_method == "Backward":

        if (
            len(negative_perturbed_outputs) != len(original_inputs)
            or len(negative_perturbed_inputs) != len(original_inputs)
        ):
            raise Exception(
                "Invalid data shapes. All inputs and outputs arrays "
                "must have the same length"
            )

        sensitivity_coefficients = calculate_backward_coefficients(
            negative_perturbed_outputs=negative_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            negative_perturbed_inputs=negative_perturbed_inputs,
            original_inputs=original_inputs,
            relative_flag=relative_flag,
        )

        # Backward Sensitivity Coefficient Uncertainty Propagation

        if error_propagation_flag:

            if relative_flag:
                coefficient_errors = (
                    calculate_relative_backward_coefficient_errors(
                        original_inputs=original_inputs,
                        negative_perturbed_inputs=(
                            negative_perturbed_inputs
                        ),
                        unperturbed_output=unperturbed_output,
                        negative_perturbed_outputs=(
                            negative_perturbed_outputs
                        ),
                        unperturbed_output_error=(
                            unperturbed_output_error
                        ),
                        negative_perturbed_output_errors=(
                            negative_perturbed_output_errors
                        ),
                    )
                )
            else:
                coefficient_errors = (
                    calculate_absolute_backward_coefficient_errors(
                        original_inputs=original_inputs,
                        negative_perturbed_inputs=(
                            negative_perturbed_inputs
                        ),
                        unperturbed_output_error=(
                            unperturbed_output_error
                        ),
                        negative_perturbed_output_errors=(
                            negative_perturbed_output_errors
                        ),
                    )
                )

    # Central Sensitivity Coefficients

    elif sens_calculation_method == "Central":

        if (
            len(positive_perturbed_outputs) != len(original_inputs)
            or len(negative_perturbed_outputs) != len(original_inputs)
        ):
            raise Exception(
                "Invalid data shapes. All inputs and outputs arrays "
                "must have the same length"
            )

        sensitivity_coefficients = calculate_central_coefficients(
            positive_perturbed_outputs=positive_perturbed_outputs,
            negative_perturbed_outputs=negative_perturbed_outputs,
            unperturbed_output=unperturbed_output,
            original_inputs=original_inputs,
            positive_perturbed_inputs=positive_perturbed_inputs,
            negative_perturbed_inputs=negative_perturbed_inputs,
            relative_flag=relative_flag,
        )

        # Central Sensitivity Coefficient Uncertainty Propagation

        if error_propagation_flag:

            if relative_flag:
                coefficient_errors = (
                    calculate_relative_central_coefficient_errors(
                        original_inputs=original_inputs,
                        positive_perturbed_inputs=(
                            positive_perturbed_inputs
                        ),
                        negative_perturbed_inputs=(
                            negative_perturbed_inputs
                        ),
                        unperturbed_output=unperturbed_output,
                        positive_perturbed_outputs=(
                            positive_perturbed_outputs
                        ),
                        negative_perturbed_outputs=(
                            negative_perturbed_outputs
                        ),
                        unperturbed_output_error=(
                            unperturbed_output_error
                        ),
                        positive_perturbed_output_errors=(
                            positive_perturbed_output_errors
                        ),
                        negative_perturbed_output_errors=(
                            negative_perturbed_output_errors
                        ),
                    )
                )
            else:
                coefficient_errors = (
                    calculate_absolute_central_coefficient_errors(
                        positive_perturbed_inputs=(
                            positive_perturbed_inputs
                        ),
                        negative_perturbed_inputs=(
                            negative_perturbed_inputs
                        ),
                        positive_perturbed_output_errors=(
                            positive_perturbed_output_errors
                        ),
                        negative_perturbed_output_errors=(
                            negative_perturbed_output_errors
                        ),
                    )
                )

    else:
        raise Exception(
            "Invalid sensitivity coefficient calculation method"
        )

    # Calculate the uncertainty using the sensitivity coefficients and
    # covariance matrix

    propagated_uncertainty = np.sqrt(
        sensitivity_coefficients
        @ covariance_matrix
        @ sensitivity_coefficients.T
    )

    # Calculate the error of the propagated uncertainty if desired

    if coefficient_errors is not None:

        variance_error = (
            calculate_direct_perturbation_variance_error(
                sensitivity_coefficients=sensitivity_coefficients,
                coefficient_errors=coefficient_errors,
                covariance_matrix=covariance_matrix,
                sens_calculation_method=sens_calculation_method,
                relative_flag=relative_flag,
                original_inputs=original_inputs,
                positive_perturbed_inputs=positive_perturbed_inputs,
                negative_perturbed_inputs=negative_perturbed_inputs,
                unperturbed_output=unperturbed_output,
                positive_perturbed_outputs=positive_perturbed_outputs,
                negative_perturbed_outputs=negative_perturbed_outputs,
                unperturbed_output_error=unperturbed_output_error,
            )
        )

        uncertainty_error = calculate_uncertainty_error(
            propagated_uncertainty=propagated_uncertainty,
            variance_error=variance_error,
        )

    # Print the calculated uncertainty and potentially its associated error

    if error_propagation_flag:

        print(
            "The direct perturbation uncertainty is: "
            + str(propagated_uncertainty)
            + " ± "
            + str(uncertainty_error)
        )

        return propagated_uncertainty, uncertainty_error

    print(
        "The direct perturbation uncertainty is: "
        + str(propagated_uncertainty)
    )

    return propagated_uncertainty


def calculate_random_sampling_uncertainty(
    perturbed_outputs,
    error_propagation_flag=False,
    error_propagation_type=None,
    perturbed_output_errors=None,
):
    """
    Calculates the standard deviation of a set of perturbed outputs.
    This standard deviation serves as the uncertainty calculated using
    the random sampling method.

    Parameters
    ----------
    perturbed_outputs : list or ndarray
        Set of output parameters calculated using inputs perturbed using
        randomly sampled perturbation coefficients.

    error_propagation_flag : bool, optional
        Flag to determine if first-order error propagation to obtain the
        uncertainty of the calculated random sampling uncertainty.
        Default is False.

    error_propagation_type : str, optional
        Type of error to be propagated to the random sampling uncertainty.
        Current options are Monte Carlo "MC" and finite sampling
        "Finite Sampling".
        Default is None

    perturbed_output_errors : list or ndarray
        Set of errors associated with the outputs within the
        perturbed_outputs input. Required to perform first-order error
        propagation.
        Default is None.

    Returns
    -------
    propagated_uncertainty : float
        Calculated uncertainty of the outputs due to the uncertainties
        of the inputs. Assumes that the propagated uncertainty to the
        outputs is the square root of the variance of the perturbed
        outputs.

    uncertainty_error : float, optional
        Propagated error associated with propagated_uncertainty calculated
        using a simple first-order error propagation scheme.
    """

    # Check that the type of perturbed_outputs is np.ndarray, and change
    # to it if necessary
    if type(perturbed_outputs) is not np.ndarray:
        perturbed_outputs = np.array(perturbed_outputs)

    # Check if perturbed_output_errors was given, and convert it to a
    # np.ndarray if necessary
    if perturbed_output_errors is not None:
        if type(perturbed_output_errors) is not np.ndarray:
            perturbed_output_errors = np.array(
                perturbed_output_errors
            )

    # Find the total number of perturbed outputs
    n = len(perturbed_outputs)

    # Calculate the mean of the perturbed outputs
    mean_output = np.mean(perturbed_outputs)

    # Find the squared distances between the individual perturbed outputs
    # and the mean perturbed output
    squared_distances = (
        perturbed_outputs - mean_output
    ) ** 2

    # Calculate the random sampling uncertainty
    propagated_uncertainty = np.sqrt(
        np.sum(squared_distances) / (n - 1)
    )

    # Calculate the error of the random sampling variance and uncertainty
    if error_propagation_flag:

        # Monte Carlo uncertainties
        if error_propagation_type == "MC":

            variance_error = (
                calculate_random_sampling_variance_mc_error(
                    perturbed_outputs=perturbed_outputs,
                    mean_output=mean_output,
                    perturbed_output_errors=(
                        perturbed_output_errors
                    ),
                )
            )

            uncertainty_error = (
                calculate_uncertainty_error(
                    propagated_uncertainty=(
                        propagated_uncertainty
                    ),
                    variance_error=variance_error,
                )
            )

        # Finite Sampling uncertainties
        elif error_propagation_type == "Finite Sampling":

            uncertainty_error = (
                calculate_random_sampling_uncertainty_finite_sampling_error(
                    propagated_uncertainty=(
                        propagated_uncertainty
                    ),
                    perturbed_outputs=perturbed_outputs,
                )
            )

    if error_propagation_flag:

        # Print the random sampling uncertainty and its associated error
        print(
            "The random sampling uncertainty is: "
            + str(propagated_uncertainty)
            + " ± "
            + str(uncertainty_error)
        )

        return propagated_uncertainty, uncertainty_error

    # Print the random sampling uncertainty
    print(
        "The random sampling uncertainty is: "
        + str(propagated_uncertainty)
    )

    return propagated_uncertainty
