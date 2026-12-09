# Internal functions to assist with WINDIGO's data post-processing capabilities.
# Not intended to be called directly by users.

import numpy as np
import matplotlib.pyplot as plt


def check_input_types(
        inputs
        ):
    """
    Checks if the associated inputs are of type ndarray, and if not converts
    them to the ndarray data type.

    Parameters
    ----------
    inputs : list
        List of the inputs to be checked and possibly converted to the ndarray
        data type.

    Returns
    -------
    modified_inputs : list
        List of the original inputs that are all formatted to the ndarray data
        type.
    """
    # Create a blank list to store the modified inputs
    modified_inputs = []

    # Iterate over the inputs and convert their data type to ndarrays if needed
    for item in inputs:
        if type(item) is not np.ndarray:
            item = np.array(item)
        modified_inputs.append(item)

    return modified_inputs


def calculate_forward_coefficients(
    positive_perturbed_outputs,
    unperturbed_output,
    positive_perturbed_inputs,
    original_inputs,
    relative_flag,
):
    """
    Calculates sensitivity coefficients using a forward-differencing method.
    Performs an additional multiplication to non-dimensionalize the
    coefficients into their relative forms if needed.

    Parameters
    ----------
    positive_perturbed_outputs : ndarray
        Outputs from simulations that utilized positively perturbed inputs.

    unperturbed_output : float
        Output from a simulation that used unperturbed inputs. This is the
        reference value that perturbed outputs deviate from.

    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    relative_flag : bool
        Flag used to determine whether the sensitivity coefficients will be in
        their absolute or relative forms.

    Returns
    -------
    coefficients : ndarray
        Numpy array of either relative or absolute sensitivity coefficients.
    """
    # Calculate the absolute sensitivity coefficients using forward differencing
    coefficients = (
        positive_perturbed_outputs - unperturbed_output
    ) / (positive_perturbed_inputs - original_inputs)

    # Convert the absolute coefficients to relative ones if needed
    if relative_flag:
        coefficients = coefficients * (original_inputs / unperturbed_output)

    return coefficients

def calculate_relative_forward_coefficient_errors(
    original_inputs,
    positive_perturbed_inputs,
    unperturbed_output,
    positive_perturbed_outputs,
    unperturbed_output_error,
    positive_perturbed_output_errors
):

    """ 
    Calculates the errors of the forward-differencing relative sensitivity coefficients

    Parameters
    ----------
    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    unperturbed_output : float
        Output from the simulations obtained using unperturbed inputs.
    
    positive_perturbed_outputs : ndarray
        Outputs from simulations that utilized positively perturbed inputs.

    unperturbed_output_error : float
        Error of the output parameter calculated using unperturbed inputs.

    positive_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using positively-perturbed
        inputs.

    Returns
    ----------
    relative_coefficient_errors : ndarray
        Errors of the relative sensitivity coefficients
    """

    input_factor = original_inputs/(positive_perturbed_inputs - original_inputs)
    relative_coefficient_error_term1 = input_factor * (-1*positive_perturbed_outputs/unperturbed_output**2)
    relative_coefficient_error_term2 = input_factor * (1/unperturbed_output)
    relative_coefficient_error = np.sqrt(relative_coefficient_error_term1**2 * unperturbed_output_error**2 
                                         + relative_coefficient_error_term2**2 * positive_perturbed_output_errors**2)

    return relative_coefficient_error

def calculate_absolute_forward_coefficient_errors(
    original_inputs,
    positive_perturbed_inputs,
    unperturbed_output_error,
    positive_perturbed_output_errors
):
    
    """ 
    Calculates the errors of the forward-differencing absolute sensitivity coefficients

    Parameters
    ----------
    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    unperturbed_output_error : float
        Error of the output parameter calculated using unperturbed inputs.

    positive_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using positively-perturbed
        inputs.

    Returns
    ----------
    absolute_coefficient_errors : ndarray
        Errors of the absolute sensitivity coefficients
    """

    absolute_coefficients_errors = ((1/(positive_perturbed_inputs - original_inputs)) *
                                    np.sqrt(positive_perturbed_output_errors**2 + unperturbed_output_error**2))

    return absolute_coefficients_errors 

def calculate_backward_coefficients(
    negative_perturbed_outputs,
    unperturbed_output,
    negative_perturbed_inputs,
    original_inputs,
    relative_flag,
):
    """
    Calculates sensitivity coefficients using a backward-differencing method.
    Performs an additional multiplication to non-dimensionalize the
    coefficients into their relative forms if needed.

    Parameters
    ----------
    negative_perturbed_outputs : ndarray
        Outputs from simulations that utilized negatively perturbed inputs.

    unperturbed_output : float
        Output from a simulation that used unperturbed inputs.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.

    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    relative_flag : bool
        Flag used to determine whether the sensitivity coefficients will be in
        their absolute or relative forms.

    Returns
    -------
    coefficients : ndarray
        Numpy array of either relative or absolute sensitivity coefficients.
    """
    # Calculate the absolute sensitivity coefficients using backward differencing
    coefficients = (
        unperturbed_output - negative_perturbed_outputs
    ) / (original_inputs - negative_perturbed_inputs)

    # Convert the absolute coefficients to relative ones if needed
    if relative_flag:
        coefficients = coefficients * (original_inputs / unperturbed_output)

    return coefficients

def calculate_relative_backward_coefficient_errors(
        original_inputs,
        negative_perturbed_inputs,
        unperturbed_output,
        negative_perturbed_outputs,
        unperturbed_output_error,
        negative_perturbed_output_errors,
):

    """ 
    Calculates the errors of the backward-differencing relative sensitivity coefficients

    Parameters
    ----------
    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.

    unperturbed_output : float
        Output from the simulations obtained using unperturbed inputs.
    
    negative_perturbed_outputs : ndarray
        Outputs from simulations that utilized negatively perturbed inputs.

    unperturbed_output_error : float
        Error of the output parameter calculated using unperturbed inputs.

    negative_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using negatively-perturbed
        inputs.

    Returns
    ----------
    relative_coefficient_errors : ndarray
        Errors of the relative sensitivity coefficients
    """

    input_factor = original_inputs/(negative_perturbed_inputs - original_inputs)
    relative_coefficient_error_term1 = input_factor * (negative_perturbed_outputs/unperturbed_output**2)
    relative_coefficient_error_term2 = input_factor * (-1/unperturbed_output)
    relative_coefficient_errors = np.sqrt(relative_coefficient_error_term1**2 * unperturbed_output_error**2
                                          + relative_coefficient_error_term2**2 * negative_perturbed_output_errors**2)

    return relative_coefficient_errors

def calculate_absolute_backward_coefficient_errors(
    original_inputs,
    negative_perturbed_inputs,
    unperturbed_output_error,
    negative_perturbed_output_errors
):
    
    """
    Calculates the errors of the backward-differencing absolute sensitivity coefficients

    Parameters
    ----------
    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.

    unperturbed_output_error : float
        Error of the output parameter calculated using unperturbed inputs.

    negative_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using negatively-perturbed
        inputs.

    Returns
    ----------
    absolute_coefficient_errors : ndarray
        Errors of the absolute sensitivity coefficients
    """

    absolute_coefficient_errors = ((1/(original_inputs - negative_perturbed_inputs)) * 
                                   np.sqrt(unperturbed_output_error**2 + negative_perturbed_output_errors**2))
    
    return absolute_coefficient_errors

def calculate_central_coefficients(
    positive_perturbed_outputs,
    negative_perturbed_outputs,
    unperturbed_output,
    original_inputs,
    positive_perturbed_inputs,
    negative_perturbed_inputs,
    relative_flag,
):
    """
    Calculates sensitivity coefficients using a central-differencing method.
    Performs an additional multiplication to non-dimensionalize the
    coefficients into their relative forms if needed.

    Parameters
    ----------
    positive_perturbed_outputs : ndarray
        Outputs from simulations that utilized positively perturbed inputs.

    negative_perturbed_outputs : ndarray
        Outputs from simulations that utilized negatively perturbed inputs.

    unperturbed_output : float
        Output from a simulation that used unperturbed inputs.

    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.         

    relative_flag : bool
        Flag used to determine whether the sensitivity coefficients will be in
        their absolute or relative forms.

    Returns
    -------
    coefficients : ndarray
        Numpy array of either relative or absolute sensitivity coefficients.
    """
    # Calculate absolute coefficients using central differencing
    coefficients = (
        positive_perturbed_outputs - negative_perturbed_outputs
    ) / (positive_perturbed_inputs - negative_perturbed_inputs)

    # Convert the absolute coefficients to relative ones if needed
    if relative_flag:
        coefficients = coefficients * (original_inputs / unperturbed_output)

    return coefficients

def calculate_relative_central_coefficient_errors(
        original_inputs,
        positive_perturbed_inputs,
        negative_perturbed_inputs,
        unperturbed_output,
        positive_perturbed_outputs,
        negative_perturbed_outputs,
        unperturbed_output_error,
        positive_perturbed_output_errors,
        negative_perturbed_output_errors,
):

    """ 
    Calculates the errors of the backward-differencing relative sensitivity coefficients

    Parameters
    ----------
    original_inputs : ndarray
        Unperturbed inputs used to obtain the unperturbed simulation output(s)
        of interest.

    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.

    unperturbed_output : float
        Output from the simulations obtained using unperturbed inputs.

    positive_perturbed_outputs : ndarray
        Outputs from simulations that utilized positive perturbed inputs.
    
    negative_perturbed_outputs : ndarray
        Outputs from simulations that utilized negatively perturbed inputs.

    unperturbed_output_error : float
        Error of the output parameter calculated using unperturbed inputs.

    positive_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using positively-perturbed
        inputs.

    negative_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using negatively-perturbed
        inputs.

    Returns
    ----------
    relative_coefficient_errors : ndarray
        Errors of the relative sensitivity coefficients
    """

    input_factor = original_inputs/(positive_perturbed_inputs - negative_perturbed_inputs)
    relative_sensitivity_error_term1 = (input_factor/unperturbed_output**2) * (negative_perturbed_outputs -
                                                                                       positive_perturbed_outputs)
    relative_sensitivity_error_term2 = input_factor * (1/unperturbed_output)
    relative_sensitivity_error_term3 = input_factor * (-1/unperturbed_output)
    relative_coefficient_errors = np.sqrt(relative_sensitivity_error_term1**2 * unperturbed_output_error**2
                                          + relative_sensitivity_error_term2**2 * positive_perturbed_output_errors**2
                                          + relative_sensitivity_error_term3**2 * negative_perturbed_output_errors**2)

    return relative_coefficient_errors

def calculate_absolute_central_coefficient_errors(
        positive_perturbed_inputs,
        negative_perturbed_inputs,
        positive_perturbed_output_errors,
        negative_perturbed_output_errors
):
    
    """
    Calculates the errors of the central-differencing absolute sensitivity coefficients

    Parameters
    ----------
    positive_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs.

    negative_perturbed_inputs : ndarray
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs.

    positive_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using positively-perturbed
        inputs.

    negative_perturbed_output_errors : ndarray
        Errors of the output parameters calculated using negatively-perturbed
        inputs.

    Returns
    ----------
    absolute_coefficient_errors : ndarray
        Errors of the absolute sensitivity coefficients
    """

    absolute_coefficient_errors = ((1/(positive_perturbed_inputs - negative_perturbed_inputs)) * 
                                   np.sqrt(positive_perturbed_output_errors**2 + negative_perturbed_output_errors**2))
    
    return absolute_coefficient_errors

def convert_per_lethargy(
        relative_parameters, 
        energy_grid_MeV
        ):
    """
    Converts a set of relative parameters to being per lethargy
    width based on a given energy grid.

    Parameters
    ----------
    relative_parameters : ndarray
        Relative sensitivity coefficients or relative sensitivity
        coefficient errors to be made per lethargy width.

    energy_grid_MeV : ndarray
        Energy bounds of the perturbation intervals used for finding the
        relative sensitivity coefficients.

    Returns
    -------
    relative_parameters_per_lethargy : ndarray
        Relative parameters converted to be per lethargy width.
    """
    # Create an array of lethargy widths
    lethargy_widths = []

    for ii in range(len(energy_grid_MeV) - 1):
        lethargy_width = np.log(
            energy_grid_MeV[ii + 1] / energy_grid_MeV[ii]
        )
        lethargy_widths.append(lethargy_width)

    lethargy_widths = np.array(lethargy_widths)

    # Compute the relative sensitivity per lethargy width
    relative_parameters_per_lethargy = (
        relative_parameters / lethargy_widths
    )

    # Add an extra zero to assist with plotting
    relative_parameters_per_lethargy = np.insert(
        relative_parameters_per_lethargy, 0, 0
    )

    return relative_parameters_per_lethargy


def plot_relative_sens(
        relative_sens_per_lethargy, 
        energy_grid_MeV,
        error_propagation_flag=False,
        relative_sens_error_per_lethargy=None,
        ):
    """
    Generates a plot of the relative sensitivity coefficients per lethargy width
    plotted against the incident neutron energy in MeV.

    Parameters
    ----------
    relative_sens_per_lethargy : ndarray
        Relative sensitivity coefficients per lethargy width.

    energy_grid_MeV : ndarray
        Energy bounds of the perturbation intervals used for finding the
        relative sensitivity coefficients.

    error_propagation_flag : bool, optional
        Flag to determine if propagated errors will be plotted on the relative
        sensitivity plot.
        Default is False.

    relative_sens_error_per_lethargy : ndarray, optional
        Relative sensitivity coefficient per lethargy errors to be potentially
        included as error bars within the relative sensitivity plots.
        Default is None.
    """
    # Plot the sensitivity profile
    fig, ax = plt.subplots(figsize=(8, 6))

    ax.step(energy_grid_MeV, relative_sens_per_lethargy, color="black")
    if error_propagation_flag:
        # Calculate the midpoints of the energy grid of interest
        energy_midpoints = []
        for ii in range(0, len(energy_grid_MeV)-1):
            energy_midpoints.append((energy_grid_MeV[ii] + energy_grid_MeV[ii+1])/2)
        energy_midpoints = np.array(energy_midpoints)
        # Add an additional zero to the energy midpoints for plotting
        energy_midpoints = np.insert(energy_midpoints, 0, 0)
        # Plot the error bars within the relative sensitivity plot
        ax.errorbar(energy_midpoints, relative_sens_per_lethargy, yerr = relative_sens_error_per_lethargy, 
                    fmt = 'none', color = 'black', capsize = 3)

    ax.tick_params(axis="x", labelsize=18)
    ax.tick_params(axis="y", labelsize=18)
    ax.set_xscale("log")
    ax.set_xlabel("Energy (MeV)", fontsize=18)
    ax.set_ylabel("Relative Sensitivity Per Lethargy Width", fontsize=18)
    ax.grid()

    plt.tight_layout()
    plt.savefig("RelativeSensitivityPlot.png", dpi=350, bbox_inches="tight")
    plt.show()

def calculate_direct_perturbation_variance_error(
    sensitivity_coefficients,
    coefficient_errors,
    covariance_matrix,
    sens_calculation_method,
    relative_flag,
    original_inputs=None,
    positive_perturbed_inputs=None,
    negative_perturbed_inputs=None,
    unperturbed_output=None,
    positive_perturbed_outputs=None,
    negative_perturbed_outputs=None,
    unperturbed_output_error=None,
):
    """
    Calculates the error of the variance calculated from the direct
    perturbation methodology utilizing the Sandwich Rule.

    Parameters
    ----------
    sensitivity_coefficients : ndarray
        Set of sensitivity coefficients relating the inputs and
        outputs of interest.

    coefficient_errors : ndarray
        Errors associated with the coefficients within
        sensitivity_coefficients.

    covariance_matrix : ndarray
        Matrix representing the covariances between the original inputs
        that are subsequently altered as part of the direct perturbation
        uncertainty quantification procedure.

    sens_calculation_method : str
        Desired method used to calculate sensitivity coefficients.
        Options: Forward, Backward, Central

    relative_flag : bool
        Flag used to determine whether the sensitivity coefficients will be in
        their absolute or relative forms.

    original_inputs : ndarray, optional
        Unperturbed inputs used to obtain the unperturbed simulation
        output(s) of interest. Required for Forward and Backward sensitivity
        coefficient calculations.
        Default is None.

    positive_perturbed_inputs : ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        positive_perturbed_outputs. Required for the Forward and Central
        sensitivity coefficient calculations.
        Default is None.

    negative_perturbed_inputs : ndarray, optional
        Inputs used in simulations to obtain the outputs given in
        negative_perturbed_outputs. Required for the Backward and Central
        sensitivity coefficient calculations.
        Default is None.

    unperturbed_output : float, optional
        Output from a simulation that used unperturbed inputs. This
        is the reference value that perturbed outputs deviate from.
        Required for Forward and Backward sensitivity coefficient
        calculations.
        Default is None.

    positive_perturbed_outputs : ndarray, optional
        Outputs from simulations that utilized positively-perturbed
        inputs. Required for Forward and Central sensitivity coefficient
        calculations.
        Default is None.

    negative_perturbed_outputs : ndarray, optional
        Outputs from simulations that utilized negatively-perturbed
        inputs. Required for Backward and Central sensitivity coefficient
        calculations.
        Default is None.

    unperturbed_output_error : float, optional
        Error of the output parameter calculated using unperturbed inputs.
        Default is None.

    Returns
    -------
    variance_error : float
        The error associated with the variance of the uncertainty propagated
        using the direct perturbation methodology.
    """
    # Set an initial value for the uncertainty of the variance
    variance_error = 0

    # Forward Differencing Variance Uncertainty
    if sens_calculation_method == "Forward":

        # Forward Differencing with Relative Sensitivity Coefficients
        if relative_flag:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    positive_perturbed_inputs[kk]
                    - original_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

                for ii in range(len(sensitivity_coefficients)):

                    xi_i = 0

                    if ii <= kk:
                        continue

                    for jj in range(len(sensitivity_coefficients)):
                        xi_i += (
                            2
                            * sensitivity_coefficients[jj]
                            * covariance_matrix[ii, jj]
                        )

                    eta_i = (
                        positive_perturbed_inputs[ii]
                        - original_inputs[ii]
                    )

                    variance_error += (
                        2
                        * (
                            xi_k
                            * xi_i
                            * original_inputs[kk]
                            * original_inputs[ii]
                            * positive_perturbed_outputs[kk]
                            * positive_perturbed_outputs[ii]
                            * unperturbed_output_error**2
                        )
                        / (
                            eta_k
                            * eta_i
                            * unperturbed_output**4
                        )
                    )

        # Forward Differencing with Absolute Sensitivity Coefficients
        else:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    positive_perturbed_inputs[kk]
                    - original_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

                for ii in range(len(sensitivity_coefficients)):

                    xi_i = 0

                    if ii <= kk:
                        continue

                    for jj in range(len(sensitivity_coefficients)):
                        xi_i += (
                            2
                            * sensitivity_coefficients[jj]
                            * covariance_matrix[ii, jj]
                        )

                    eta_i = (
                        positive_perturbed_inputs[ii]
                        - original_inputs[ii]
                    )

                    variance_error += (
                        2
                        * (
                            xi_k
                            * xi_i
                            * unperturbed_output_error**2
                        )
                        / (eta_k * eta_i)
                    )

    # Backward Differencing Variance Uncertainty
    elif sens_calculation_method == "Backward":

        # Backward Differencing with Relative Sensitivity Coefficients
        if relative_flag:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    original_inputs[kk]
                    - negative_perturbed_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

                for ii in range(len(sensitivity_coefficients)):

                    xi_i = 0

                    if ii <= kk:
                        continue

                    for jj in range(len(sensitivity_coefficients)):
                        xi_i += (
                            2
                            * sensitivity_coefficients[jj]
                            * covariance_matrix[ii, jj]
                        )

                    eta_i = (
                        original_inputs[ii]
                        - negative_perturbed_inputs[ii]
                    )

                    variance_error += (
                        2
                        * (
                            xi_k
                            * xi_i
                            * original_inputs[kk]
                            * original_inputs[ii]
                            * negative_perturbed_outputs[kk]
                            * negative_perturbed_outputs[ii]
                            * unperturbed_output_error**2
                        )
                        / (
                            eta_k
                            * eta_i
                            * unperturbed_output**4
                        )
                    )

        # Backward Differencing with Absolute Sensitivity Coefficients
        else:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    original_inputs[kk]
                    - negative_perturbed_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

                for ii in range(len(sensitivity_coefficients)):

                    xi_i = 0

                    if ii <= kk:
                        continue

                    for jj in range(len(sensitivity_coefficients)):
                        xi_i += (
                            2
                            * sensitivity_coefficients[jj]
                            * covariance_matrix[ii, jj]
                        )

                    eta_i = (
                        original_inputs[ii]
                        - negative_perturbed_inputs[ii]
                    )

                    variance_error += (
                        2
                        * (
                            xi_k
                            * xi_i
                            * unperturbed_output_error**2
                        )
                        / (eta_k * eta_i)
                    )

    # Central Differencing Variance Uncertainty
    elif sens_calculation_method == "Central":

        # Central Differencing with Relative Sensitivity Coefficients
        if relative_flag:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    positive_perturbed_inputs[kk]
                    - negative_perturbed_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

                for ii in range(len(sensitivity_coefficients)):

                    xi_i = 0

                    if ii <= kk:
                        continue

                    for jj in range(len(sensitivity_coefficients)):
                        xi_i += (
                            2
                            * sensitivity_coefficients[jj]
                            * covariance_matrix[ii, jj]
                        )

                    eta_i = (
                        positive_perturbed_inputs[ii]
                        - negative_perturbed_inputs[ii]
                    )

                    variance_error += (
                        2
                        * (
                            xi_k
                            * xi_i
                            * original_inputs[kk]
                            * original_inputs[ii]
                            * (
                                negative_perturbed_outputs[kk]
                                - positive_perturbed_outputs[kk]
                            )
                            * (
                                negative_perturbed_outputs[ii]
                                - positive_perturbed_outputs[ii]
                            )
                            * unperturbed_output_error**2
                        )
                        / (
                            eta_k
                            * eta_i
                            * unperturbed_output**4
                        )
                    )

        # Central Differencing with Absolute Sensitivity Coefficients
        else:

            for kk in range(len(sensitivity_coefficients)):

                xi_k = 0

                for jj in range(len(sensitivity_coefficients)):
                    xi_k += (
                        2
                        * sensitivity_coefficients[jj]
                        * covariance_matrix[kk, jj]
                    )

                eta_k = (
                    positive_perturbed_inputs[kk]
                    - negative_perturbed_inputs[kk]
                )

                variance_error += (
                    xi_k**2 * coefficient_errors[kk]**2
                )

    # Compute the uncertainty of the variance
    variance_error = np.sqrt(variance_error)

    return variance_error

def calculate_random_sampling_variance_mc_error(
    perturbed_outputs,
    mean_output,
    perturbed_output_errors,
):
    """
    Calculates the Monte Carlo error of the variance from the
    random sampling uncertainty propagation procedure.

    Parameters
    ----------
    perturbed_outputs : ndarray
        Set of output parameters calculated using inputs perturbed using
        randomly sampled perturbation coefficients.

    mean_output : float
        Calculated error of the mean of the outputs given in
        perturbed_outputs.

    perturbed_output_errors : ndarray
        Set of errors associated with the outputs within the
        perturbed_outputs input.

    Returns
    -------
    variance_error : float
        Error of the variance calculated from the random sampling
        methodology.
    """
    # Set an initial value for a summation term
    sum_term = 0

    # Calculate the sum term
    for jj in range(len(perturbed_outputs)):
        sum_term += (
            (perturbed_outputs[jj] - mean_output) ** 2
            * perturbed_output_errors[jj] ** 2
        )

    # Compute the uncertainty of the variance
    variance_error = (
        2
        / (len(perturbed_outputs) - 1)
        * np.sqrt(sum_term)
    )

    return variance_error


def calculate_random_sampling_uncertainty_finite_sampling_error(
    propagated_uncertainty,
    perturbed_outputs,
):
    """
    Calculates the finite sampling error of the uncertainty
    from the random sampling uncertainty propagation procedure.

    Parameters
    ----------
    perturbed_outputs : ndarray
        Set of output parameters calculated using inputs perturbed using
        randomly sampled perturbation coefficients.

    propagated_uncertainty : float
        Propagated uncertainty calculated using the random sampling
        methodology.

    Returns
    -------
    uncertainty_error : float
        Error of the uncertainty calculated from the random sampling
        methodology.
    """
    uncertainty_error = (
        propagated_uncertainty
        / np.sqrt(2 * (len(perturbed_outputs) - 1))
    )

    return uncertainty_error


def calculate_uncertainty_error(
    propagated_uncertainty,
    variance_error,
):
    """
    Calculate the error of the uncertainty from a given variance.
    This assumes that the uncertainty is given by the square root of
    the variance.

    Parameters
    ----------
    propagated_uncertainty : float
        Final uncertainty calculated from either the direct perturbation
        or random sampling uncertainty propagation methodology.

    variance_error : float
        Error of the variance computed from either the direct
        perturbation or random sampling uncertainty propagation
        methodology.

    Returns
    -------
    uncertainty_error : float
        Error of the uncertainty from the direct perturbation or random
        sampling uncertainty propagation methodologies.
    """
    # Calculate the error of the propagated final uncertainty
    uncertainty_error = (
        variance_error / (2 * propagated_uncertainty)
    )

    return uncertainty_error