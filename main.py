"""
MechTools V.1

A web application built with Drafter that calculates gear ratios,
output speeds, and ideal output torque for two-gear systems.

Users can save calculations, view their history, compare gear
systems, read engineering formulas, and customize display settings.

The application uses Bakery assert_equal tests to check its
calculations, input validation, and page functionality.
"""

from bakery import assert_equal
from drafter import *
from dataclasses import dataclass, field
import math


# ==========================================
# WEBSITE SETTINGS
# ==========================================

set_website_title("MechTools")

set_site_information(
    author="Cace Donnelly",
    description="Calculate gear ratios, output speed, and torque",
    sources="Thanks to the Drafter docs and my study group.",
    planning=[
        "Copy of CS1 Final Project 0_ Pick a Problem.pdf",
        "Copy of CS1 Final Project 1_ Design.pdf"
    ],
    links=["https://github.com/cacedonnelly/MechTools"]
)

hide_debug_information()
set_website_framed(False)


# ==========================================
# WEBSITE LAYOUT AND RESPONSIVE STYLING
# ==========================================

add_website_css("""
    /* ======================================
       COLOR VARIABLES
       ====================================== */

    #drafter-body-- {
        --page-bg: #FFF4E6;
        --navy: #17365D;
        --blue: #315E86;
        --blue-hover: #244766;
        --orange: #F3C28B;
        --white: #FFFFFF;
        --text: #253746;
        --border: #C8D3DE;

        width: 94%;
        max-width: 1400px;
        margin: 0 auto;
        padding: 24px;
        box-sizing: border-box;

        color: var(--text);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 17px;
        line-height: 1.6;
    }

    /* ======================================
       PAGE BACKGROUND
       ====================================== */

    body {
        background-color: #FFF4E6;
        color: #253746;
        margin: 0;
    }

    /* ======================================
       HEADINGS
       ====================================== */

    #drafter-body-- h1,
    #drafter-body-- h2,
    #drafter-body-- h3,
    #drafter-body-- h4 {
        color: #17365D;
        font-family: Arial, Helvetica, sans-serif;
        font-weight: 700;
        line-height: 1.25;
    }

    #drafter-body-- h1 {
        font-size: clamp(30px, 4vw, 44px);
        margin-top: 10px;
        margin-bottom: 24px;
        padding-bottom: 12px;
        border-bottom: 3px solid #F3C28B;
    }

    #drafter-body-- h2 {
        font-size: 26px;
        margin-top: 24px;
        margin-bottom: 14px;
    }

    /* ======================================
       LINKS AND NAVIGATION
       ====================================== */

    #drafter-body-- a {
        color: #245783;
        font-weight: 600;
        text-decoration: underline;
        text-underline-offset: 3px;
    }

    #drafter-body-- a:hover {
        color: #17365D;
        text-decoration-thickness: 2px;
    }

    #drafter-body-- a:focus-visible {
        outline: 3px solid #C2762B;
        outline-offset: 4px;
        border-radius: 3px;
    }

    /* ======================================
       BUTTONS
       ====================================== */

    #drafter-body-- button,
    #drafter-body-- input[type="submit"] {
        background-color: #315E86;
        color: #FFFFFF;
        border: 2px solid #315E86;
        border-radius: 8px;
        padding: 11px 20px;
        font-size: 16px;
        font-weight: 600;
        cursor: pointer;
        transition: background-color 0.2s ease,
                    border-color 0.2s ease;
    }

    #drafter-body-- button:hover,
    #drafter-body-- input[type="submit"]:hover {
        background-color: #244766;
        border-color: #244766;
        color: #FFFFFF;
    }

    #drafter-body-- button:focus-visible,
    #drafter-body-- input[type="submit"]:focus-visible {
        outline: 3px solid #C2762B;
        outline-offset: 3px;
    }

    /* ======================================
       INPUT BOXES AND DROPDOWNS
       ====================================== */

    #drafter-body-- input[type="text"],
    #drafter-body-- input[type="number"],
    #drafter-body-- select,
    #drafter-body-- textarea {
        background-color: #FFFFFF;
        color: #253746;
        border: 1px solid #A7B7C8;
        border-radius: 7px;
        padding: 11px 12px;
        font-size: 16px;
        box-sizing: border-box;
    }

    #drafter-body-- input:focus,
    #drafter-body-- select:focus,
    #drafter-body-- textarea:focus {
        border-color: #315E86;
        outline: 3px solid #B9D7ED;
        outline-offset: 1px;
    }

    /* ======================================
       CALCULATOR FORM
       ====================================== */

    #drafter-body-- .calculator-form {
        display: flex;
        flex-direction: column;
        width: 100%;
        max-width: 650px;

        background-color: #FFFFFF;
        border: 1px solid #E5D6C5;
        border-radius: 14px;

        padding: 28px;
        margin: 20px 0 24px;

        box-sizing: border-box;
        box-shadow: 0 4px 16px rgba(23, 54, 93, 0.07);
    }

    /* ======================================
       INDIVIDUAL CALCULATOR FIELDS
       ====================================== */

    #drafter-body-- .calculator-field {
        display: flex;
        flex-direction: column;
        align-items: stretch;
        gap: 7px;
        margin-bottom: 20px;
        width: 100%;
        color: #17365D;
        font-weight: 600;
    }

    #drafter-body-- .calculator-field input {
        display: block;
        width: 100%;
        max-width: 100%;
        min-width: 0;
        margin: 0;
        padding: 12px;
        box-sizing: border-box;
        font-weight: 400;
    }

    /* ======================================
       CALCULATOR SUBMIT BUTTON
       ====================================== */

    #drafter-body-- .calculator-submit {
        width: 100%;
        margin-top: 6px;
    }

    #drafter-body-- .calculator-submit button {
        display: block;
        width: 100%;
        padding: 14px 20px;
    }

    /* ======================================
       HORIZONTAL DIVIDERS
       ====================================== */

    #drafter-body-- hr {
        border: none;
        border-top: 2px solid #E8BE91;
        margin: 24px 0 14px;
    }

    /* ======================================
       MOBILE AND TABLET RESPONSIVENESS
       ====================================== */

    @media (max-width: 768px) {
        #drafter-body-- {
            width: 100%;
            padding: 16px;
            font-size: 16px;
        }

        #drafter-body-- .calculator-form {
            max-width: 100%;
            padding: 20px;
        }

        #drafter-body-- h1 {
            font-size: 30px;
        }
    }

    @media (max-width: 480px) {
        #drafter-body-- {
            padding: 12px;
        }

        #drafter-body-- .calculator-form {
            padding: 16px;
            margin: 14px 0;
        }

        #drafter-body-- .calculator-field {
            margin-bottom: 16px;
        }

        #drafter-body-- button {
            max-width: 100%;
        }
    }

    /* Respect reduced-motion preferences */
    @media (prefers-reduced-motion: reduce) {
        #drafter-body-- button {
            transition: none;
        }
    }
""")

# ==========================================
# DATACLASSES
# ==========================================

@dataclass
class GearCalculation:
    """
    Stores the information needed for one gear calculation.

    Attributes:
        name (str): Name assigned to the gear system.
        driver_teeth (int): Number of teeth on the driving gear.
        driven_teeth (int): Number of teeth on the driven gear.
        input_rpm (float): Rotational speed of the driving gear.
        input_torque (float): Input torque in newton-meters.
    """

    name: str
    driver_teeth: int
    driven_teeth: int
    input_rpm: float
    input_torque: float


@dataclass
class State:
    """
    Stores information used throughout the MechTools website.

    Attributes:
        history: List of previously saved gear calculations.
        selected_name: Name of the currently selected calculation.
        comparison_name: Name of the second system being compared.
        display_mode: Determines whether results are detailed or simple.
        show_formulas: Determines whether formulas appear in results.
        gear_name: Most recently entered gear system name.
        driver_input: Most recently entered driver gear teeth.
        driven_input: Most recently entered driven gear teeth.
        rpm_input: Most recently entered input speed.
        torque_input: Most recently entered input torque.

    The state also preserves calculator inputs when validation
    fails, allowing users to correct their entries.
    """

    history: list[GearCalculation] = field(default_factory=list)
    selected_name: str = ""
    comparison_name: str = ""
    display_mode: str = "Detailed"
    show_formulas: str = "Yes"

    # Remember the user's calculator inputs
    gear_name: str = "System"
    driver_input: str = ""
    driven_input: str = ""
    rpm_input: str = ""
    torque_input: str = ""


# ==========================================
# CALCULATION FUNCTIONS
# ==========================================

def gear_ratio(gear: GearCalculation) -> float:
    """
    Calculate the gear ratio of a two-gear system.

    Args:
        gear (GearCalculation): Gear system containing the
            driving and driven gear tooth counts.

    Returns:
        float: The driven gear teeth divided by the
        driving gear teeth.
    """
    return gear.driven_teeth / gear.driver_teeth


def output_rpm(gear: GearCalculation) -> float:
    """
    Calculate the output speed of a gear system.

    The output speed is found by dividing the input RPM
    by the gear ratio. The ratio is not rounded before
    division to prevent inaccurate results.

    Args:
        gear (GearCalculation): Gear system containing
            the input RPM and gear tooth counts.

    Returns:
        float: The output rotational speed in RPM.
    """
    return gear.input_rpm / gear_ratio(gear)


def output_torque(gear: GearCalculation) -> float:
    """
    Calculate the ideal output torque of a gear system.

    The input torque is multiplied by the gear ratio.
    This calculation assumes no energy losses.

    Args:
        gear (GearCalculation): Gear system containing
            the input torque and gear tooth counts.

    Returns:
        float: The ideal output torque in newton-meters.
    """
    return gear.input_torque * gear_ratio(gear)


def find_gear(state: State, name: str):
    """
    Search saved calculations for a gear system by name.

    Args:
        state (State): Current application state containing
            the calculation history.
        name (str): Name of the gear system to find.

    Returns:
        GearCalculation or None: The matching gear calculation
        if found, or None if no matching name exists.
    """
    for gear in state.history:
        if gear.name == name:
            return gear
    return None


# ==========================================
# NAVIGATION
# ==========================================

def navigation():
    """
    Create the navigation links displayed on website pages.

    The links allow users to move between the home page,
    calculator, history, comparison, guide, and settings.

    Returns:
        list: Drafter components containing the navigation
        links and formatting elements.
    """
    return [
        LineBreak(),
        HorizontalRule(),
        Link("Home", "index"),
        " | ",
        Link("Calculator", "calculator"),
        " | ",
        Link("History", "history"),
        " | ",
        Link("Compare", "compare"),
        " | ",
        Link("Guide", "guide"),
        " | ",
        Link("Settings", "settings")
    ]


# ==========================================
# DISPLAY HELPERS
# ==========================================

def gear_summary(gear: GearCalculation):
    """
    Create a formatted summary of a gear calculation.

    The summary displays the gear system name, gear ratio,
    output RPM, and ideal output torque.

    Args:
        gear (GearCalculation): Gear system to summarize.

    Returns:
        list: Drafter components and formatted strings
        displaying the gear calculation results.
    """
    return [
        Header(gear.name),

        "Gear Ratio: " +
        str(round(gear_ratio(gear), 2)) + ":1\n",

        "Output RPM: " +
        str(round(output_rpm(gear), 2)) + "\n",

        "Ideal Output Torque: " +
        str(round(output_torque(gear), 2)) + " N-m\n"
    ]


def error_page(state: State, title: str, message: str) -> Page:
    """
    Display an error message when calculator input is invalid.

    The page explains the error and provides a button that
    returns the user to the calculator. Previous inputs
    remain saved in the application state.

    Args:
        state (State): Current application state.
        title (str): Heading displayed on the error page.
        message (str): Explanation of the input error.

    Returns:
        Page: Drafter page showing the error and navigation.
    """
    return Page(state, [
        Header(title),
        message,
        "\nYour previous inputs have been saved.\n",
        Button("Try Again", "calculator"),
        *navigation()
    ])


# ==========================================
# ROUTE 1: HOME
# ==========================================

@route
def index(state: State) -> Page:
    """
    Display the MechTools home page.

    The home page introduces the calculator, displays the
    number of saved calculations, and provides navigation.

    Args:
        state (State): Current application state.

    Returns:
        Page: Drafter home page.
    """
    return Page(state, [
        Header("MechTools"),
        "Welcome to the Gear Ratio Calculator!\n",
        "Calculate gear ratios, output speed, and torque.\n",

        "Saved calculations: " +
        str(len(state.history)) + "\n",

        Button("Get Started", "calculator"),
        *navigation()
    ])


# ==========================================
# ROUTE 2: CALCULATOR
# ==========================================

@route
def calculator(state: State) -> Page:
    """
    Display the gear calculator input form.

    The form asks for the system name, driving gear teeth,
    driven gear teeth, input RPM, and input torque.

    Previously entered values are displayed using the state.
    The form uses styled Div components for vertical layout.

    Args:
        state (State): Current application state containing
            the user's previous calculator inputs.

    Returns:
        Page: Drafter page containing the calculator form.
    """
    return Page(state, [
        Header("Gear Calculator"),

        Div(
            Div(
                "Gear system name:",
                TextBox("name", state.gear_name),
                classes="calculator-field"
            ),

            Div(
                "Driver gear teeth:",
                TextBox("driver_teeth", state.driver_input),
                classes="calculator-field"
            ),

            Div(
                "Driven gear teeth:",
                TextBox("driven_teeth", state.driven_input),
                classes="calculator-field"
            ),

            Div(
                "Input speed (RPM):",
                TextBox("input_rpm", state.rpm_input),
                classes="calculator-field"
            ),

            Div(
                "Input torque (N-m):",
                TextBox("input_torque", state.torque_input),
                classes="calculator-field"
            ),

            Div(
                Button("Calculate and Save", "calculate"),
                classes="calculator-submit"
            ),

            classes="calculator-form"
        ),

        *navigation()
    ])


# ==========================================
# ROUTE 3: CALCULATE AND VALIDATE
# ==========================================

@route
def calculate(state: State, name: str,
              driver_teeth: str, driven_teeth: str,
              input_rpm: str, input_torque: str) -> Page:
    """
    Validate calculator inputs and save a gear calculation.

    The function checks for missing information, invalid
    numbers, zero or negative values, extremely large
    values, and duplicate system names.

    If an error occurs, the user is shown an error page.
    If all inputs are valid, a GearCalculation is created
    and added to the calculation history.

    Args:
        state (State): Current application state.
        name (str): User-selected gear system name.
        driver_teeth (str): Number of driving gear teeth.
        driven_teeth (str): Number of driven gear teeth.
        input_rpm (str): Input rotational speed.
        input_torque (str): Input torque in newton-meters.

    Returns:
        Page: Results page for valid inputs or an error
        page explaining why the input was rejected.
    """

    # Save everything the user typed BEFORE checking errors
    state.gear_name = name
    state.driver_input = driver_teeth
    state.driven_input = driven_teeth
    state.rpm_input = input_rpm
    state.torque_input = input_torque

    # ERROR 1: Missing information
    if (name.strip() == "" or
        driver_teeth.strip() == "" or
        driven_teeth.strip() == "" or
        input_rpm.strip() == "" or
        input_torque.strip() == ""):

        return error_page(
            state,
            "Missing Information",
            "Please fill in all fields before calculating."
        )

    # ERROR 2: Invalid numbers
    try:
        driver_teeth = int(driver_teeth)
        driven_teeth = int(driven_teeth)
        input_rpm = float(input_rpm)
        input_torque = float(input_torque)

    except ValueError:
        return error_page(
            state,
            "Invalid Input",
            "Please enter valid numbers. Gear teeth must be whole numbers."
        )

    # ERROR 3: Zero or negative gear teeth
    if driver_teeth <= 0 or driven_teeth <= 0:
        return error_page(
            state,
            "Invalid Gear Sizes",
            "Both gears must have more than zero teeth."
        )

    # ERROR 4: Extremely large gear sizes
    if driver_teeth > 10000 or driven_teeth > 10000:
        return error_page(
            state,
            "Invalid Gear Size",
            "Please enter no more than 10,000 teeth per gear."
        )

    # ERROR 5: NaN or infinity
    if (not math.isfinite(input_rpm) or
        not math.isfinite(input_torque)):

        return error_page(
            state,
            "Invalid Number",
            "Please enter finite numbers for RPM and torque."
        )

    # ERROR 6: Negative RPM or torque
    if input_rpm < 0 or input_torque < 0:
        return error_page(
            state,
            "Invalid Input",
            "RPM and torque cannot be negative."
        )

    # ERROR 7: Extremely large RPM or torque
    if input_rpm > 1000000000 or input_torque > 1000000000:
        return error_page(
            state,
            "Input Too Large",
            "RPM and torque must be no more than one billion."
        )

    # ERROR 8: Duplicate names
    name = name.strip()

    if find_gear(state, name) is not None:
        return error_page(
            state,
            "Name Already Used",
            "Please choose a different name for this gear system."
        )

    # All inputs are valid
    gear = GearCalculation(
        name,
        driver_teeth,
        driven_teeth,
        input_rpm,
        input_torque
    )

    state.history.append(gear)
    state.selected_name = name

    return results(state)


# ==========================================
# ROUTE 4: RESULTS
# ==========================================

@route
def results(state: State) -> Page:
    """
    Display the results of the selected gear calculation.

    The page shows the gear ratio, output speed, and ideal
    output torque. Detailed mode also provides explanations
    and optionally displays the formulas used.

    Args:
        state (State): Current application state containing
            the selected calculation and display settings.

    Returns:
        Page: Drafter page showing calculation results,
        or a message if no calculation is selected.
    """

    gear = find_gear(state, state.selected_name)

    if gear is None:
        return Page(state, [
            Header("No Calculation Selected"),
            "Please calculate a gear system first.",
            Button("Open Calculator", "calculator"),
            *navigation()
        ])

    content = [
        Header("Calculation Results"),
        Header(gear.name),

        "Gear Ratio: " +
        str(round(gear_ratio(gear), 2)) + ":1\n",

        "Output RPM: " +
        str(round(output_rpm(gear), 2)) + "\n",

        "Ideal Output Torque: " +
        str(round(output_torque(gear), 2)) + " N-m\n"
    ]

    # Detailed mode displays extra explanations
    if state.display_mode == "Detailed":

        if gear_ratio(gear) > 1:
            content.append(
                "This system reduces speed and increases ideal torque.\n"
            )

        elif gear_ratio(gear) < 1:
            content.append(
                "This system increases speed and reduces ideal torque.\n"
            )

        else:
            content.append(
                "This system has a 1:1 gear ratio.\n"
            )

        if state.show_formulas == "Yes":
            content.extend([
                Header("Formulas Used"),
                "Gear Ratio = Driven Teeth / Driver Teeth\n",
                "Output RPM = Input RPM / Gear Ratio\n",
                "Ideal Output Torque = Input Torque * Gear Ratio\n"
            ])

    content.extend([
        "Calculations assume two external gears without losses.\n",
        Button("Calculate Another", "calculator"),
        *navigation()
    ])

    return Page(state, content)


# ==========================================
# ROUTE 5: HISTORY
# ==========================================

@route
def history(state: State) -> Page:
    """
    Display previously saved gear calculations.

    If no calculations exist, the page displays a message.
    Otherwise, it lists the saved calculations and provides
    an option to delete a selected calculation.

    Args:
        state (State): Current application state containing
            the saved calculation history.

    Returns:
        Page: Drafter page showing saved calculations
        and deletion controls.
    """

    content = [Header("Saved Calculations")]

    if len(state.history) == 0:
        content.append(
            "No calculations have been saved yet."
        )

    else:
        names = []

        for gear in state.history:
            content.extend(gear_summary(gear))
            names.append(gear.name)

        content.extend([
            Header("Delete a Calculation"),
            "Choose the calculation to delete:",
            SelectBox("name", names),
            Button("Delete Calculation", "delete_record")
        ])

    content.extend(navigation())
    return Page(state, content)


# ==========================================
# ROUTE 6: DELETE CALCULATION
# ==========================================

@route
def delete_record(state: State, name: str) -> Page:
    """
    Remove a selected gear calculation from history.

    The function creates a new history list without the
    selected calculation. It also clears the selected
    or comparison name if that calculation was deleted.

    Args:
        state (State): Current application state.
        name (str): Name of the calculation to delete.

    Returns:
        Page: Updated history page after deletion.
    """

    updated_history = []

    for gear in state.history:
        if gear.name != name:
            updated_history.append(gear)

    state.history = updated_history

    if state.selected_name == name:
        state.selected_name = ""

    if state.comparison_name == name:
        state.comparison_name = ""

    return history(state)


# ==========================================
# ROUTE 7: COMPARISON
# ==========================================

@route
def compare(state: State) -> Page:
    """
    Display the gear system comparison selection page.

    Users must have at least two saved gear calculations
    before they can compare systems.

    If enough calculations exist, the page provides two
    selection boxes for choosing the systems to compare.

    Args:
        state (State): Current application state containing
            the saved gear calculations.

    Returns:
        Page: Drafter comparison selection page.
    """

    content = [Header("Compare Gear Systems")]

    if len(state.history) < 2:
        content.append(
            "Please save at least two calculations before comparing."
        )

    else:
        names = []

        for gear in state.history:
            names.append(gear.name)

        content.extend([
            "Select the first gear system:",
            SelectBox("first_name", names),

            "Select the second gear system:",
            SelectBox("second_name", names),

            Button("Compare", "compare_results")
        ])

    content.extend(navigation())
    return Page(state, content)


# ==========================================
# ROUTE 8: COMPARISON RESULTS
# ==========================================

@route
def compare_results(state: State,
                    first_name: str,
                    second_name: str) -> Page:
    """
    Compare the performance of two saved gear systems.

    The function finds both selected systems and checks
    that they exist and have different names.

    It then compares their output RPM and ideal output
    torque to determine which system produces higher values.

    Args:
        state (State): Current application state.
        first_name (str): Name of the first gear system.
        second_name (str): Name of the second gear system.

    Returns:
        Page: Comparison results showing both systems
        and their performance differences, or an error
        page if the selection is invalid.
    """

    first = find_gear(state, first_name)
    second = find_gear(state, second_name)

    if first is None or second is None:
        return Page(state, [
            Header("Comparison Error"),
            "One or both calculations could not be found.",
            Button("Try Again", "compare"),
            *navigation()
        ])

    if first_name == second_name:
        return Page(state, [
            Header("Choose Different Systems"),
            "Please select two different gear systems.",
            Button("Try Again", "compare"),
            *navigation()
        ])

    state.selected_name = first_name
    state.comparison_name = second_name

    content = [
        Header("Gear Comparison"),
        *gear_summary(first),
        *gear_summary(second)
    ]

    if output_rpm(first) > output_rpm(second):
        content.append(
            first.name + " has the higher output RPM.\n"
        )

    elif output_rpm(first) < output_rpm(second):
        content.append(
            second.name + " has the higher output RPM.\n"
        )

    else:
        content.append(
            "Both systems have the same output RPM.\n"
        )

    if output_torque(first) > output_torque(second):
        content.append(
            first.name + " has the higher ideal output torque.\n"
        )

    elif output_torque(first) < output_torque(second):
        content.append(
            second.name + " has the higher ideal output torque.\n"
        )

    else:
        content.append(
            "Both systems have the same ideal output torque.\n"
        )

    content.extend([
        Button("Compare Again", "compare"),
        *navigation()
    ])

    return Page(state, content)


# ==========================================
# ROUTE 9: FORMULA GUIDE
# ==========================================

@route
def guide(state: State) -> Page:
    """
    Display an engineering formula reference guide.

    The guide explains how to calculate gear ratios,
    output speeds, and ideal output torque.

    It also provides an example using a 20-tooth driver
    gear and a 60-tooth driven gear.

    Args:
        state (State): Current application state.

    Returns:
        Page: Drafter page containing engineering formulas,
        an example calculation, and navigation links.
    """ormulas on detailed results?",
        SelectBox(
            "show_formulas",
            ["Yes", "No"],
            state.show_formulas
        ),

        Button("Save Settings", "save_settings"),
        *navigation()
    ])


# ==========================================
# ROUTE 11: SAVE SETTINGS
# ==========================================

@route
def save_settings(state: State,
                  display_mode: str,
                  show_formulas: str) -> Page:
    """
    Save the user's selected display preferences.

    The function updates the application's display mode
    and formula visibility settings.

    A confirmation page displays the saved preferences.

    Args:
        state (State): Current application state.
        display_mode (str): Selected results display mode,
            either Detailed or Simple.
        show_formulas (str): Formula visibility preference,
            either Yes or No.

    Returns:
        Page: Drafter confirmation page showing the
        updated settings.
    """

    state.display_mode = display_mode
    state.show_formulas = show_formulas

    return Page(state, [
        Header("Settings Saved"),

        "Display Mode: " + state.display_mode + "\n",
        "Show Formulas: " + state.show_formulas + "\n",

        Button("Back to Settings", "settings"),
        *navigation()
    ])

# ==========================================
# MECHTOOLS V.1 - UNIT TESTS
# ==========================================

# ==========================================
# TEST 1: GEAR RATIO
# ==========================================

gear1 = GearCalculation("Test1", 20, 60, 1200, 10)
gear2 = GearCalculation("Test2", 60, 20, 1200, 10)
gear3 = GearCalculation("Test3", 50, 50, 1000, 5)

assert_equal(gear_ratio(gear1), 3.0)
assert_equal(round(gear_ratio(gear2), 2), 0.33)
assert_equal(gear_ratio(gear3), 1.0)

# ==========================================
# TEST 2: OUTPUT RPM
# ==========================================

assert_equal(output_rpm(gear1), 400.0)
assert_equal(output_rpm(gear2), 3600.0)
assert_equal(output_rpm(gear3), 1000.0)

# Regression test for the division-by-zero bug
gear_small = GearCalculation("Small", 1000, 1, 1200, 10)
assert_equal(output_rpm(gear_small), 1200000.0)

# ==========================================
# TEST 3: OUTPUT TORQUE
# ==========================================

assert_equal(output_torque(gear1), 30.0)
assert_equal(round(output_torque(gear2), 2), 3.33)
assert_equal(output_torque(gear3), 5.0)

# ==========================================
# TEST 4: FIND GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

assert_equal(find_gear(test_state, "Test1"), gear1)
assert_equal(find_gear(test_state, "Test2"), gear2)
assert_equal(find_gear(test_state, "Missing"), None)

# ==========================================
# TEST 5: NAVIGATION
# ==========================================

nav = navigation()

assert_equal(nav[2], Link("Home", "index"))
assert_equal(nav[4], Link("Calculator", "calculator"))
assert_equal(nav[6], Link("History", "history"))
assert_equal(nav[8], Link("Compare", "compare"))
assert_equal(nav[10], Link("Guide", "guide"))
assert_equal(nav[12], Link("Settings", "settings"))

# ==========================================
# TEST 6: GEAR SUMMARY
# ==========================================

summary = gear_summary(gear1)

assert_equal(summary[0], Header("Test1"))
assert_equal(summary[1], "Gear Ratio: 3.0:1\n")
assert_equal(summary[2], "Output RPM: 400.0\n")
assert_equal(summary[3], "Ideal Output Torque: 30.0 N-m\n")

# ==========================================
# TEST 7: ERROR PAGE
# ==========================================

test_state = State()

error_result = error_page(
    test_state,
    "Test Error",
    "Something went wrong."
)

assert_equal(error_result.state, test_state)
assert_equal(error_result.content[0], Header("Test Error"))
assert_equal(
    error_result.content[1],
    "Something went wrong."
)
assert_equal(
    error_result.content[3],
    Button("Try Again", "calculator")
)

# ==========================================
# TEST 8: HOME PAGE
# ==========================================

test_state = State()
home_page = index(test_state)

assert_equal(home_page.state, test_state)
assert_equal(home_page.content[0], Header("MechTools"))
assert_equal(
    home_page.content[3],
    "Saved calculations: 0\n"
)

test_state.history.append(gear1)
home_page = index(test_state)

assert_equal(
    home_page.content[3],
    "Saved calculations: 1\n"
)

# ==========================================
# TEST 9: CALCULATOR PAGE
# ==========================================

test_state = State()
calculator_page = calculator(test_state)

# Check that the calculator returns the correct state
assert_equal(calculator_page.state, test_state)

# Check the calculator page title
assert_equal(
    calculator_page.content[0],
    Header("Gear Calculator")
)

# Check that the calculator includes the form
assert_equal(
    isinstance(calculator_page.content[1], Div),
    True
)

# Check that the calculator preserves saved inputs
test_state = State()
test_state.gear_name = "Test System"
test_state.driver_input = "20"
test_state.driven_input = "60"
test_state.rpm_input = "1200"
test_state.torque_input = "10"

calculator_page = calculator(test_state)

assert_equal(calculator_page.state.gear_name, "Test System")
assert_equal(calculator_page.state.driver_input, "20")
assert_equal(calculator_page.state.driven_input, "60")
assert_equal(calculator_page.state.rpm_input, "1200")
assert_equal(calculator_page.state.torque_input, "10")

# ==========================================
# TEST 10: CALCULATE - VALID INPUT
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear A",
    "20",
    "60",
    "1200",
    "10"
)

assert_equal(len(test_state.history), 1)
assert_equal(test_state.history[0].name, "Gear A")
assert_equal(test_state.history[0].driver_teeth, 20)
assert_equal(test_state.history[0].driven_teeth, 60)
assert_equal(test_state.selected_name, "Gear A")
assert_equal(test_state.gear_name, "Gear A")
assert_equal(test_state.driver_input, "20")
assert_equal(test_state.driven_input, "60")
assert_equal(test_state.rpm_input, "1200")
assert_equal(test_state.torque_input, "10")

# ==========================================
# TEST 11: CALCULATE - MISSING INPUT
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear B",
    "",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Missing Information")
)

assert_equal(len(test_state.history), 0)
assert_equal(test_state.gear_name, "Gear B")
assert_equal(test_state.driver_input, "")

# ==========================================
# TEST 12: CALCULATE - INVALID NUMBERS
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear C",
    "abc",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Input")
)
assert_equal(len(test_state.history), 0)

# ==========================================
# TEST 13: CALCULATE - ZERO TEETH
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear D",
    "0",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Sizes")
)
assert_equal(len(test_state.history), 0)

# ==========================================
# TEST 14: CALCULATE - NEGATIVE TEETH
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear E",
    "-20",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Sizes")
)

# ==========================================
# TEST 15: CALCULATE - LARGE GEARS
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear F",
    "10001",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Size")
)

# ==========================================
# TEST 16: CALCULATE - INFINITY
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear G",
    "20",
    "60",
    "inf",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Number")
)

# ==========================================
# TEST 17: CALCULATE - NEGATIVE RPM
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear H",
    "20",
    "60",
    "-1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Input")
)

# ==========================================
# TEST 18: CALCULATE - LARGE RPM
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear I",
    "20",
    "60",
    "1000000001",
    "10"
)

assert_equal(
    result.content[0],
    Header("Input Too Large")
)

# ==========================================
# TEST 19: CALCULATE - DUPLICATE NAME
# ==========================================

test_state = State()

calculate(
    test_state,
    "Same",
    "20",
    "60",
    "1200",
    "10"
)

result = calculate(
    test_state,
    "Same",
    "30",
    "90",
    "1500",
    "15"
)

assert_equal(
    result.content[0],
    Header("Name Already Used")
)
assert_equal(len(test_state.history), 1)

# ==========================================
# TEST 20: RESULTS PAGE
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.selected_name = "Test1"

result = results(test_state)

assert_equal(
    result.content[0],
    Header("Calculation Results")
)
assert_equal(
    result.content[1],
    Header("Test1")
)
assert_equal(
    result.content[2],
    "Gear Ratio: 3.0:1\n"
)
assert_equal(
    result.content[3],
    "Output RPM: 400.0\n"
)

# ==========================================
# TEST 21: RESULTS - NO SELECTION
# ==========================================

test_state = State()
result = results(test_state)

assert_equal(
    result.content[0],
    Header("No Calculation Selected")
)

# ==========================================
# TEST 22: HISTORY PAGE - EMPTY
# ==========================================

test_state = State()
result = history(test_state)

assert_equal(
    result.content[0],
    Header("Saved Calculations")
)
assert_equal(
    result.content[1],
    "No calculations have been saved yet."
)

# ==========================================
# TEST 23: HISTORY PAGE - SAVED
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = history(test_state)

assert_equal(
    result.content[0],
    Header("Saved Calculations")
)
assert_equal(
    result.content[1],
    Header("Test1")
)

# ==========================================
# TEST 24: DELETE CALCULATION
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)
test_state.selected_name = "Test1"

result = delete_record(test_state, "Test1")

assert_equal(len(test_state.history), 1)
assert_equal(test_state.history[0].name, "Test2")
assert_equal(test_state.selected_name, "")
assert_equal(
    result.content[0],
    Header("Saved Calculations")
)

# ==========================================
# TEST 25: COMPARE - NOT ENOUGH GEARS
# ==========================================

test_state = State()
result = compare(test_state)

assert_equal(
    result.content[0],
    Header("Compare Gear Systems")
)
assert_equal(
    result.content[1],
    "Please save at least two calculations before comparing."
)

# ==========================================
# TEST 26: COMPARE PAGE - TWO GEARS
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

result = compare(test_state)

assert_equal(
    result.content[0],
    Header("Compare Gear Systems")
)
assert_equal(
    result.content[2],
    SelectBox("first_name", ["Test1", "Test2"])
)
assert_equal(
    result.content[4],
    SelectBox("second_name", ["Test1", "Test2"])
)

# ==========================================
# TEST 27: COMPARISON RESULTS
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

result = compare_results(
    test_state,
    "Test1",
    "Test2"
)

assert_equal(
    result.content[0],
    Header("Gear Comparison")
)
assert_equal(test_state.selected_name, "Test1")
assert_equal(test_state.comparison_name, "Test2")

# ==========================================
# TEST 28: COMPARE - SAME GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = compare_results(
    test_state,
    "Test1",
    "Test1"
)

assert_equal(
    result.content[0],
    Header("Choose Different Systems")
)

# ==========================================
# TEST 29: COMPARE - MISSING GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = compare_results(
    test_state,
    "Test1",
    "Missing"
)

assert_equal(
    result.content[0],
    Header("Comparison Error")
)

# ==========================================
# TEST 30: FORMULA GUIDE
# ==========================================

test_state = State()
result = guide(test_state)

assert_equal(
    result.content[0],
    Header("Engineering Formula Guide")
)
assert_equal(
    result.content[1],
    Header("Gear Ratio")
)
assert_equal(
    result.content[2],
    "Gear Ratio = Driven Teeth / Driver Teeth\n"
)

# ==========================================
# TEST 31: SETTINGS PAGE
# ==========================================

test_state = State()
result = settings(test_state)

assert_equal(
    result.content[0],
    Header("Settings")
)
assert_equal(
    result.content[2],
    SelectBox(
        "display_mode",
        ["Detailed", "Simple"],
        "Detailed"
    )
)

# ==========================================
# TEST 32: SAVE SETTINGS
# ==========================================

test_state = State()

result = save_settings(
    test_state,
    "Simple",
    "No"
)

assert_equal(test_state.display_mode, "Simple")
assert_equal(test_state.show_formulas, "No")

assert_equal(
    result.content[0],
    Header("Settings Saved")
)
assert_equal(
    result.content[1],
    "Display Mode: Simple\n"
)

# ==========================================
# END OF UNIT TESTS
# ==========================================

# ==========================================
# START WEBSITE
# ==========================================

start_server(State())


    return Page(state, [
        Header("Engineering Formula Guide"),

        Header("Gear Ratio"),
        "Gear Ratio = Driven Teeth / Driver Teeth\n",

        Header("Output Speed"),
        "Output RPM = Input RPM / Gear Ratio\n",

        Header("Output Torque"),
        "Ideal Output Torque = Input Torque * Gear Ratio\n",

        Header("Example"),
        "Driver Gear: 20 teeth\n",
        "Driven Gear: 60 teeth\n",
        "Input Speed: 1200 RPM\n",
        "Input Torque: 10 N-m\n",

        "Gear Ratio: 3:1\n",
        "Output Speed: 400 RPM\n",
        "Ideal Output Torque: 30 N-m\n",

        "These formulas apply to a two-gear ideal system.\n",

        *navigation()
    ])


# ==========================================
# ROUTE 10: SETTINGS
# ==========================================

@route
def settings(state: State) -> Page:
    """
    Display the application settings page.

    Users can select between detailed and simple results
    and choose whether formulas appear in detailed mode.

    The current settings are displayed as selected values.

    Args:
        state (State): Current application state containing
            the user's display preferences.

    Returns:
        Page: Drafter settings page with selection controls.
    """

    return Page(state, [
        Header("Settings"),

        "Results display mode:",
        SelectBox(
            "display_mode",
            ["Detailed", "Simple"],
            state.display_mode
        ),

        "Show formulas on detailed results?",
        SelectBox(
            "show_formulas",
            ["Yes", "No"],
            state.show_formulas
        ),

        Button("Save Settings", "save_settings"),
        *navigation()
    ])


# ==========================================
# ROUTE 11: SAVE SETTINGS
# ==========================================

@route
def save_settings(state: State,
                  display_mode: str,
                  show_formulas: str) -> Page:
    """
    Save the user's selected display preferences.

    The function updates the application's display mode
    and formula visibility settings.

    A confirmation page displays the saved preferences.

    Args:
        state (State): Current application state.
        display_mode (str): Selected results display mode,
            either Detailed or Simple.
        show_formulas (str): Formula visibility preference,
            either Yes or No.

    Returns:
        Page: Drafter confirmation page showing the
        updated settings.
    """

    state.display_mode = display_mode
    state.show_formulas = show_formulas

    return Page(state, [
        Header("Settings Saved"),

        "Display Mode: " + state.display_mode + "\n",
        "Show Formulas: " + state.show_formulas + "\n",

        Button("Back to Settings", "settings"),
        *navigation()
    ])

# ==========================================
# MECHTOOLS V.1 - UNIT TESTS
# ==========================================

# ==========================================
# TEST 1: GEAR RATIO
# ==========================================

gear1 = GearCalculation("Test1", 20, 60, 1200, 10)
gear2 = GearCalculation("Test2", 60, 20, 1200, 10)
gear3 = GearCalculation("Test3", 50, 50, 1000, 5)

assert_equal(gear_ratio(gear1), 3.0)
assert_equal(round(gear_ratio(gear2), 2), 0.33)
assert_equal(gear_ratio(gear3), 1.0)

# ==========================================
# TEST 2: OUTPUT RPM
# ==========================================

assert_equal(output_rpm(gear1), 400.0)
assert_equal(output_rpm(gear2), 3600.0)
assert_equal(output_rpm(gear3), 1000.0)

# Regression test for the division-by-zero bug
gear_small = GearCalculation("Small", 1000, 1, 1200, 10)
assert_equal(output_rpm(gear_small), 1200000.0)

# ==========================================
# TEST 3: OUTPUT TORQUE
# ==========================================

assert_equal(output_torque(gear1), 30.0)
assert_equal(round(output_torque(gear2), 2), 3.33)
assert_equal(output_torque(gear3), 5.0)

# ==========================================
# TEST 4: FIND GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

assert_equal(find_gear(test_state, "Test1"), gear1)
assert_equal(find_gear(test_state, "Test2"), gear2)
assert_equal(find_gear(test_state, "Missing"), None)

# ==========================================
# TEST 5: NAVIGATION
# ==========================================

nav = navigation()

assert_equal(nav[2], Link("Home", "index"))
assert_equal(nav[4], Link("Calculator", "calculator"))
assert_equal(nav[6], Link("History", "history"))
assert_equal(nav[8], Link("Compare", "compare"))
assert_equal(nav[10], Link("Guide", "guide"))
assert_equal(nav[12], Link("Settings", "settings"))

# ==========================================
# TEST 6: GEAR SUMMARY
# ==========================================

summary = gear_summary(gear1)

assert_equal(summary[0], Header("Test1"))
assert_equal(summary[1], "Gear Ratio: 3.0:1\n")
assert_equal(summary[2], "Output RPM: 400.0\n")
assert_equal(summary[3], "Ideal Output Torque: 30.0 N-m\n")

# ==========================================
# TEST 7: ERROR PAGE
# ==========================================

test_state = State()

error_result = error_page(
    test_state,
    "Test Error",
    "Something went wrong."
)

assert_equal(error_result.state, test_state)
assert_equal(error_result.content[0], Header("Test Error"))
assert_equal(
    error_result.content[1],
    "Something went wrong."
)
assert_equal(
    error_result.content[3],
    Button("Try Again", "calculator")
)

# ==========================================
# TEST 8: HOME PAGE
# ==========================================

test_state = State()
home_page = index(test_state)

assert_equal(home_page.state, test_state)
assert_equal(home_page.content[0], Header("MechTools"))
assert_equal(
    home_page.content[3],
    "Saved calculations: 0\n"
)

test_state.history.append(gear1)
home_page = index(test_state)

assert_equal(
    home_page.content[3],
    "Saved calculations: 1\n"
)

# ==========================================
# TEST 9: CALCULATOR PAGE
# ==========================================

test_state = State()
calculator_page = calculator(test_state)

# Check that the calculator returns the correct state
assert_equal(calculator_page.state, test_state)

# Check the calculator page title
assert_equal(
    calculator_page.content[0],
    Header("Gear Calculator")
)

# Check that the calculator includes the form
assert_equal(
    isinstance(calculator_page.content[1], Div),
    True
)

# Check that the calculator preserves saved inputs
test_state = State()
test_state.gear_name = "Test System"
test_state.driver_input = "20"
test_state.driven_input = "60"
test_state.rpm_input = "1200"
test_state.torque_input = "10"

calculator_page = calculator(test_state)

assert_equal(calculator_page.state.gear_name, "Test System")
assert_equal(calculator_page.state.driver_input, "20")
assert_equal(calculator_page.state.driven_input, "60")
assert_equal(calculator_page.state.rpm_input, "1200")
assert_equal(calculator_page.state.torque_input, "10")

# ==========================================
# TEST 10: CALCULATE - VALID INPUT
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear A",
    "20",
    "60",
    "1200",
    "10"
)

assert_equal(len(test_state.history), 1)
assert_equal(test_state.history[0].name, "Gear A")
assert_equal(test_state.history[0].driver_teeth, 20)
assert_equal(test_state.history[0].driven_teeth, 60)
assert_equal(test_state.selected_name, "Gear A")
assert_equal(test_state.gear_name, "Gear A")
assert_equal(test_state.driver_input, "20")
assert_equal(test_state.driven_input, "60")
assert_equal(test_state.rpm_input, "1200")
assert_equal(test_state.torque_input, "10")

# ==========================================
# TEST 11: CALCULATE - MISSING INPUT
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear B",
    "",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Missing Information")
)

assert_equal(len(test_state.history), 0)
assert_equal(test_state.gear_name, "Gear B")
assert_equal(test_state.driver_input, "")

# ==========================================
# TEST 12: CALCULATE - INVALID NUMBERS
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear C",
    "abc",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Input")
)
assert_equal(len(test_state.history), 0)

# ==========================================
# TEST 13: CALCULATE - ZERO TEETH
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear D",
    "0",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Sizes")
)
assert_equal(len(test_state.history), 0)

# ==========================================
# TEST 14: CALCULATE - NEGATIVE TEETH
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear E",
    "-20",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Sizes")
)

# ==========================================
# TEST 15: CALCULATE - LARGE GEARS
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear F",
    "10001",
    "60",
    "1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Gear Size")
)

# ==========================================
# TEST 16: CALCULATE - INFINITY
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear G",
    "20",
    "60",
    "inf",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Number")
)

# ==========================================
# TEST 17: CALCULATE - NEGATIVE RPM
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear H",
    "20",
    "60",
    "-1200",
    "10"
)

assert_equal(
    result.content[0],
    Header("Invalid Input")
)

# ==========================================
# TEST 18: CALCULATE - LARGE RPM
# ==========================================

test_state = State()

result = calculate(
    test_state,
    "Gear I",
    "20",
    "60",
    "1000000001",
    "10"
)

assert_equal(
    result.content[0],
    Header("Input Too Large")
)

# ==========================================
# TEST 19: CALCULATE - DUPLICATE NAME
# ==========================================

test_state = State()

calculate(
    test_state,
    "Same",
    "20",
    "60",
    "1200",
    "10"
)

result = calculate(
    test_state,
    "Same",
    "30",
    "90",
    "1500",
    "15"
)

assert_equal(
    result.content[0],
    Header("Name Already Used")
)
assert_equal(len(test_state.history), 1)

# ==========================================
# TEST 20: RESULTS PAGE
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.selected_name = "Test1"

result = results(test_state)

assert_equal(
    result.content[0],
    Header("Calculation Results")
)
assert_equal(
    result.content[1],
    Header("Test1")
)
assert_equal(
    result.content[2],
    "Gear Ratio: 3.0:1\n"
)
assert_equal(
    result.content[3],
    "Output RPM: 400.0\n"
)

# ==========================================
# TEST 21: RESULTS - NO SELECTION
# ==========================================

test_state = State()
result = results(test_state)

assert_equal(
    result.content[0],
    Header("No Calculation Selected")
)

# ==========================================
# TEST 22: HISTORY PAGE - EMPTY
# ==========================================

test_state = State()
result = history(test_state)

assert_equal(
    result.content[0],
    Header("Saved Calculations")
)
assert_equal(
    result.content[1],
    "No calculations have been saved yet."
)

# ==========================================
# TEST 23: HISTORY PAGE - SAVED
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = history(test_state)

assert_equal(
    result.content[0],
    Header("Saved Calculations")
)
assert_equal(
    result.content[1],
    Header("Test1")
)

# ==========================================
# TEST 24: DELETE CALCULATION
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)
test_state.selected_name = "Test1"

result = delete_record(test_state, "Test1")

assert_equal(len(test_state.history), 1)
assert_equal(test_state.history[0].name, "Test2")
assert_equal(test_state.selected_name, "")
assert_equal(
    result.content[0],
    Header("Saved Calculations")
)

# ==========================================
# TEST 25: COMPARE - NOT ENOUGH GEARS
# ==========================================

test_state = State()
result = compare(test_state)

assert_equal(
    result.content[0],
    Header("Compare Gear Systems")
)
assert_equal(
    result.content[1],
    "Please save at least two calculations before comparing."
)

# ==========================================
# TEST 26: COMPARE PAGE - TWO GEARS
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

result = compare(test_state)

assert_equal(
    result.content[0],
    Header("Compare Gear Systems")
)
assert_equal(
    result.content[2],
    SelectBox("first_name", ["Test1", "Test2"])
)
assert_equal(
    result.content[4],
    SelectBox("second_name", ["Test1", "Test2"])
)

# ==========================================
# TEST 27: COMPARISON RESULTS
# ==========================================

test_state = State()
test_state.history.append(gear1)
test_state.history.append(gear2)

result = compare_results(
    test_state,
    "Test1",
    "Test2"
)

assert_equal(
    result.content[0],
    Header("Gear Comparison")
)
assert_equal(test_state.selected_name, "Test1")
assert_equal(test_state.comparison_name, "Test2")

# ==========================================
# TEST 28: COMPARE - SAME GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = compare_results(
    test_state,
    "Test1",
    "Test1"
)

assert_equal(
    result.content[0],
    Header("Choose Different Systems")
)

# ==========================================
# TEST 29: COMPARE - MISSING GEAR
# ==========================================

test_state = State()
test_state.history.append(gear1)

result = compare_results(
    test_state,
    "Test1",
    "Missing"
)

assert_equal(
    result.content[0],
    Header("Comparison Error")
)

# ==========================================
# TEST 30: FORMULA GUIDE
# ==========================================

test_state = State()
result = guide(test_state)

assert_equal(
    result.content[0],
    Header("Engineering Formula Guide")
)
assert_equal(
    result.content[1],
    Header("Gear Ratio")
)
assert_equal(
    result.content[2],
    "Gear Ratio = Driven Teeth / Driver Teeth\n"
)

# ==========================================
# TEST 31: SETTINGS PAGE
# ==========================================

test_state = State()
result = settings(test_state)

assert_equal(
    result.content[0],
    Header("Settings")
)
assert_equal(
    result.content[2],
    SelectBox(
        "display_mode",
        ["Detailed", "Simple"],
        "Detailed"
    )
)

# ==========================================
# TEST 32: SAVE SETTINGS
# ==========================================

test_state = State()

result = save_settings(
    test_state,
    "Simple",
    "No"
)

assert_equal(test_state.display_mode, "Simple")
assert_equal(test_state.show_formulas, "No")

assert_equal(
    result.content[0],
    Header("Settings Saved")
)
assert_equal(
    result.content[1],
    "Display Mode: Simple\n"
)

# ==========================================
# END OF UNIT TESTS
# ==========================================

# ==========================================
# START WEBSITE
# ==========================================

start_server(State())
