from flask import Flask, render_template, request

app = Flask(__name__)

categories = {

    "boot": {
        "title": "BOOT & POWER",
        "questions": [
            ("q1", "Does your computer turn on?"),
            ("q2", "Do you hear unusual sounds during startup?"),
            ("q3", "Does your computer restart unexpectedly?")
        ]
    },

    "screen": {
        "title": "SCREEN PROBLEMS",
        "questions": [
            ("q1", "Is your screen completely black?"),
            ("q2", "Does your screen flicker?"),
            ("q3", "Do you see error messages on your screen?")
        ]
    },

    "slow": {
        "title": "SLOW COMPUTER",
        "questions": [
            ("q1", "Does your computer take a long time to start?"),
            ("q2", "Do applications freeze frequently?"),
            ("q3", "Is your computer slow when opening simple programs?")
        ]
    },

    "overheating": {
        "title": "OVERHEATING",
        "questions": [
            ("q1", "Does your computer become unusually hot?"),
            ("q2", "Does the cooling fan make a lot of noise?"),
            ("q3", "Does your computer shut down unexpectedly?")
        ]
    },

    "network": {
        "title": "NETWORK PROBLEMS",
        "questions": [
            ("q1", "Can your computer detect Wi-Fi networks?"),
            ("q2", "Are you connected to Wi-Fi but have no internet?"),
            ("q3", "Does your internet connection disconnect frequently?")
        ]
    }
}


knowledge_base = {

    "boot": [

        {
            "conditions": {"q1": "no"},
            "title": "POWER SUPPLY OR CONNECTION PROBLEM",
            "description": "The computer may not be receiving electrical power correctly. Possible causes include a disconnected power cable, a faulty outlet, a damaged charger or an internal hardware failure.",
            "steps": [
                "Step 1: Make sure the power cable or laptop charger is firmly connected.",
                "Step 2: Test the electrical outlet using another suitable device.",
                "Step 3: Check whether the charging indicator appears.",
                "Step 4: Disconnect unnecessary external devices.",
                "Step 5: Inspect the power cable and adapter for visible damage.",
                "Step 6: Contact a qualified technician if the problem continues.",
                "Expected Result: The computer should receive power and start normally."
            ],
            "source": "DELL"
        },

        {
            "conditions": {"q3": "yes"},
            "title": "UNEXPECTED RESTART PROBLEM",
            "description": "The computer restarts without the user's command. Possible causes include overheating, unstable power delivery, incompatible drivers, Windows system errors or hardware problems.",
            "steps": [
                "Step 1: Check whether the computer becomes unusually hot.",
                "Step 2: Make sure ventilation openings are not blocked.",
                "Step 3: Open Windows Update and check for available updates.",
                "Step 4: Check recently installed applications or drivers.",
                "Step 5: Record any error message displayed.",
                "Step 6: Run the manufacturer's hardware diagnostic tools.",
                "Step 7: Contact technical support if the problem persists.",
                "Expected Result: The computer should operate without unexpected restarts."
            ],
            "source": "MICROSOFT / DELL"
        },

        {
            "conditions": {"q2": "yes"},
            "title": "POSSIBLE HARDWARE WARNING",
            "description": "Unusual sounds during startup may indicate a mechanical or cooling-related hardware problem.",
            "steps": [
                "Step 1: Identify when the unusual sound occurs.",
                "Step 2: Check whether the sound continues after Windows starts.",
                "Step 3: Observe whether the computer becomes unusually hot.",
                "Step 4: Check for hardware warning messages.",
                "Step 5: Use the manufacturer's official diagnostic tools.",
                "Step 6: Contact a qualified technician if abnormal sounds continue.",
                "Expected Result: The computer should start without abnormal hardware sounds."
            ],
            "source": "DELL"
        }
    ],


    "screen": [

        {
            "conditions": {"q1": "yes"},
            "title": "BLACK SCREEN PROBLEM",
            "description": "The computer may be running while the display remains black. Possible causes include a disconnected display cable, incorrect display output, graphics driver problems or hardware failure.",
            "steps": [
                "Step 1: Make sure the monitor is turned on.",
                "Step 2: Check that the display cable is firmly connected.",
                "Step 3: Verify the correct input source, such as HDMI or DisplayPort.",
                "Step 4: Press Windows + Ctrl + Shift + B to reset the graphics driver.",
                "Step 5: Press Windows + P and check display modes.",
                "Step 6: Press Ctrl + Shift + Esc to check whether Task Manager opens.",
                "Step 7: Test another compatible display if available.",
                "Expected Result: The display should show the Windows desktop normally."
            ],
            "source": "MICROSOFT / DELL"
        },

        {
            "conditions": {"q2": "yes"},
            "title": "SCREEN FLICKERING",
            "description": "The display repeatedly flashes or blinks. Possible causes include an incompatible application, an outdated graphics driver or display configuration problems.",
            "steps": [
                "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                "Step 2: Observe whether Task Manager also flickers.",
                "Step 3: If it flickers, open Device Manager.",
                "Step 4: Expand Display adapters.",
                "Step 5: Check for an appropriate graphics driver update.",
                "Step 6: Check whether Roll Back Driver is available.",
                "Step 7: If Task Manager does not flicker, check incompatible applications.",
                "Expected Result: The screen should display images without repeated flickering."
            ],
            "source": "MICROSOFT"
        },

        {
            "conditions": {"q3": "yes"},
            "title": "DISPLAY ERROR",
            "description": "The computer displays an error related to graphics, screen resolution or an external monitor.",
            "steps": [
                "Step 1: Write down the exact error message.",
                "Step 2: Check that the display cable is properly connected.",
                "Step 3: Open Settings, then System, then Display.",
                "Step 4: Select the recommended resolution.",
                "Step 5: Open Device Manager and expand Display adapters.",
                "Step 6: Check the graphics adapter status.",
                "Step 7: Restart the computer and check whether the error disappears.",
                "Expected Result: The display should operate correctly."
            ],
            "source": "MICROSOFT / DELL"
        }
    ],


    "slow": [

        {
            "conditions": {"q1": "yes"},
            "title": "SLOW STARTUP",
            "description": "Windows takes an unusually long time to reach the desktop. Possible causes include too many startup applications, background processes or storage limitations.",
            "steps": [
                "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                "Step 2: Select Startup apps.",
                "Step 3: Review applications that start automatically.",
                "Step 4: Identify unnecessary applications.",
                "Step 5: Disable applications that are not needed during startup.",
                "Step 6: Do not disable important system or security components.",
                "Step 7: Check Windows Update.",
                "Step 8: Restart the computer and compare startup time.",
                "Expected Result: Windows should reach the desktop more quickly."
            ],
            "source": "MICROSOFT"
        },

        {
            "conditions": {"q2": "yes"},
            "title": "APPLICATION FREEZING",
            "description": "An application frequently stops responding. Possible causes include high CPU or memory usage, software errors or insufficient system resources.",
            "steps": [
                "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                "Step 2: Select Processes.",
                "Step 3: Locate the affected application.",
                "Step 4: Check its CPU and Memory usage.",
                "Step 5: End the task if the application remains unresponsive.",
                "Step 6: Restart the application.",
                "Step 7: Check for application updates.",
                "Step 8: Close unnecessary applications.",
                "Expected Result: The application should respond normally."
            ],
            "source": "MICROSOFT"
        },

        {
            "conditions": {"q3": "yes"},
            "title": "LOW SYSTEM PERFORMANCE",
            "description": "The computer responds slowly when opening simple programs. Possible causes include high resource usage, insufficient free storage or background applications.",
            "steps": [
                "Step 1: Open Task Manager using Ctrl + Shift + Esc.",
                "Step 2: Check CPU, Memory and Disk usage.",
                "Step 3: Close unnecessary applications.",
                "Step 4: Open Settings, then System, then Storage.",
                "Step 5: Review temporary files.",
                "Step 6: Uninstall applications that are no longer needed.",
                "Step 7: Check Windows Update.",
                "Step 8: Restart the computer and test performance.",
                "Expected Result: Applications should open more smoothly."
            ],
            "source": "MICROSOFT"
        }
    ],


    "overheating": [

        {
            "conditions": {"q1": "yes"},
            "title": "HIGH COMPUTER TEMPERATURE",
            "description": "The computer becomes unusually hot during operation. Possible causes include blocked ventilation openings, demanding applications, dust accumulation or cooling system problems.",
            "steps": [
                "Step 1: Place the computer on a hard, flat surface.",
                "Step 2: Make sure ventilation openings are not blocked.",
                "Step 3: Keep the computer away from direct sunlight.",
                "Step 4: Close applications consuming excessive CPU or GPU resources.",
                "Step 5: Allow the computer to cool down if it becomes excessively hot.",
                "Step 6: Use the manufacturer's diagnostic tools.",
                "Step 7: Contact technical support if overheating continues.",
                "Expected Result: The computer should maintain a stable operating temperature."
            ],
            "source": "DELL"
        },

        {
            "conditions": {"q1": "yes", "q2": "yes"},
            "title": "COOLING SYSTEM PROBLEM",
            "description": "The computer becomes unusually hot while the cooling fan produces excessive noise. Possible causes include obstructed ventilation, dust accumulation, high processor usage or a faulty cooling fan.",
            "steps": [
                "Step 1: Place the computer on a hard, flat surface.",
                "Step 2: Make sure ventilation openings are not covered.",
                "Step 3: Keep the computer away from excessive environmental heat.",
                "Step 4: Open Task Manager and check CPU usage.",
                "Step 5: Close unnecessary demanding applications.",
                "Step 6: Contact a qualified technician if overheating continues.",
                "Expected Result: The cooling system should maintain a stable temperature."
            ],
            "source": "DELL"
        },

        {
            "conditions": {"q2": "yes"},
            "title": "COOLING FAN NOISE",
            "description": "The cooling fan produces unusually loud or continuous noise. Possible causes include high CPU usage, blocked air vents, dust accumulation or a mechanical fan problem.",
            "steps": [
                "Step 1: Open Task Manager and review CPU usage.",
                "Step 2: Close unnecessary applications.",
                "Step 3: Place the computer on a hard, flat surface.",
                "Step 4: Make sure ventilation openings remain clear.",
                "Step 5: Use the manufacturer's official diagnostic tools.",
                "Step 6: Contact a qualified technician if abnormal mechanical sounds continue.",
                "Expected Result: The fan should operate without abnormal noise."
            ],
            "source": "DELL"
        },

        {
            "conditions": {"q3": "yes"},
            "title": "POSSIBLE THERMAL SHUTDOWN",
            "description": "The computer shuts down unexpectedly. Excessive temperature may be responsible, but power supply or battery problems can also cause unexpected shutdowns.",
            "steps": [
                "Step 1: Stop demanding tasks if the computer becomes excessively hot.",
                "Step 2: Allow the computer to cool down.",
                "Step 3: Place it on a hard, flat surface.",
                "Step 4: Make sure ventilation openings are not blocked.",
                "Step 5: Use the manufacturer's official diagnostic tools.",
                "Step 6: Contact a qualified technician if unexpected shutdowns continue.",
                "Expected Result: The computer should remain powered on during normal operation."
            ],
            "source": "DELL"
        }
    ],


    "network": [

        {
            "conditions": {"q1": "no"},
            "title": "WI-FI DETECTION PROBLEM",
            "description": "The computer cannot detect available wireless networks. Possible causes include disabled Airplane Mode, a disabled wireless adapter, a driver problem or hardware failure.",
            "steps": [
                "Step 1: Open Settings and select Network & Internet.",
                "Step 2: Make sure Airplane Mode is turned off.",
                "Step 3: Make sure Wi-Fi is enabled.",
                "Step 4: Open Device Manager.",
                "Step 5: Expand Network adapters.",
                "Step 6: Locate the wireless network adapter.",
                "Step 7: Enable the device if it is disabled.",
                "Step 8: Check for an appropriate driver update.",
                "Step 9: Restart the computer and check Wi-Fi detection.",
                "Expected Result: The computer should detect available Wi-Fi networks."
            ],
            "source": "MICROSOFT / DELL"
        },

        {
            "conditions": {"q2": "yes"},
            "title": "CONNECTED WITHOUT INTERNET",
            "description": "The computer connects to Wi-Fi but cannot access websites or online services. Possible causes include router problems, an Internet Service Provider outage or incorrect network configuration.",
            "steps": [
                "Step 1: Check whether the computer is connected to the correct Wi-Fi network.",
                "Step 2: Try opening more than one website.",
                "Step 3: Connect another device to the same network.",
                "Step 4: If other devices also have no internet, restart the router.",
                "Step 5: Disconnect from Wi-Fi and reconnect.",
                "Step 6: Run the Windows network troubleshooter.",
                "Step 7: Contact your Internet Service Provider if the problem continues.",
                "Expected Result: The computer should regain internet access."
            ],
            "source": "MICROSOFT"
        },

        {
            "conditions": {"q3": "yes"},
            "title": "UNSTABLE NETWORK CONNECTION",
            "description": "The Wi-Fi connection repeatedly disconnects or becomes unstable. Possible causes include weak wireless signal, physical obstacles, router problems or driver issues.",
            "steps": [
                "Step 1: Move the computer closer to the wireless router.",
                "Step 2: Avoid physical obstacles that may weaken the signal.",
                "Step 3: Restart the router.",
                "Step 4: Test the connection using another device.",
                "Step 5: If the problem affects only the computer, open Device Manager.",
                "Step 6: Expand Network adapters.",
                "Step 7: Check for an appropriate network driver update.",
                "Step 8: Contact your Internet Service Provider if several devices disconnect.",
                "Expected Result: The Wi-Fi connection should remain stable."
            ],
            "source": "MICROSOFT"
        }
    ]
}


def inference_engine(category, answers):

    rules = knowledge_base[category]

    matched_rules = []

    for rule in rules:

        conditions = rule["conditions"]

        if all(
            answers.get(question) == value
            for question, value in conditions.items()
        ):

            matched_rules.append(rule)

    return matched_rules

default_diagnoses = {

    "boot": {
        "title": "WINDOWS STARTUP FAILURE",
        "description": "The computer receives power, but Windows may not complete the startup process. Possible causes include damaged system files, corrupted boot configuration or incompatible drivers.",
        "steps": [
            "Step 1: Disconnect unnecessary external USB devices.",
            "Step 2: Restart the computer.",
            "Step 3: Access the Windows Recovery Environment if Windows cannot start.",
            "Step 4: Select Troubleshoot, then Advanced options.",
            "Step 5: Choose Startup Repair.",
            "Step 6: Select the Windows installation if requested.",
            "Step 7: Allow Windows to attempt startup repair.",
            "Step 8: Restart the computer.",
            "Expected Result: Windows should complete startup normally."
        ],
        "source": "MICROSOFT"
    },

    "screen": {
        "title": "DISPLAY CONFIGURATION PROBLEM",
        "description": "The screen may be using an incorrect resolution, display mode or monitor selection.",
        "steps": [
            "Step 1: Open Settings, then System, then Display.",
            "Step 2: Check the current display resolution.",
            "Step 3: Select the recommended resolution.",
            "Step 4: Check the Multiple displays section.",
            "Step 5: Press Windows + P to review display modes.",
            "Step 6: Select the appropriate display mode.",
            "Expected Result: The screen should display correctly."
        ],
        "source": "MICROSOFT"
    },

    "slow": {
        "title": "NO CLEAR PERFORMANCE ISSUE",
        "description": "Your answers do not indicate a specific performance problem.",
        "steps": [
            "Step 1: Keep Windows updated.",
            "Step 2: Monitor CPU and Memory usage using Task Manager.",
            "Step 3: Check available storage space.",
            "Step 4: Review unnecessary startup applications.",
            "Step 5: Observe whether performance symptoms appear.",
            "Expected Result: The computer should maintain stable performance."
        ],
        "source": "MICROSOFT"
    },

    "overheating": {
        "title": "NO CLEAR OVERHEATING ISSUE",
        "description": "Your answers do not indicate a clear overheating problem.",
        "steps": [
            "Step 1: Keep ventilation openings unobstructed.",
            "Step 2: Place the computer on a suitable hard surface.",
            "Step 3: Avoid exposing the computer to excessive heat.",
            "Step 4: Monitor fan behavior.",
            "Step 5: Use manufacturer's diagnostic tools if unusual symptoms appear.",
            "Expected Result: The computer should maintain normal cooling behavior."
        ],
        "source": "DELL"
    },

    "network": {
        "title": "NO CLEAR NETWORK PROBLEM",
        "description": "Your answers do not indicate a specific network problem.",
        "steps": [
            "Step 1: Make sure Wi-Fi remains enabled.",
            "Step 2: Keep the computer within a suitable distance from the router.",
            "Step 3: Check for network adapter driver updates.",
            "Step 4: Restart the router if connection problems appear.",
            "Step 5: Monitor other devices on the network.",
            "Expected Result: The network connection should remain available."
        ],
        "source": "MICROSOFT"
    }
}


def analyze_problem(category, answers):

    results = inference_engine(category, answers)

    if not results:

        results.append(default_diagnoses[category])

    return results


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/questions")
def questions():

    return render_template("questions.html")


@app.route("/diagnose/<category>", methods=["GET", "POST"])
def diagnose(category):

    problem = categories.get(category)

    if problem is None:

        return "Category not found", 404

    if request.method == "POST":

        answers = {}

        for question_id, question_text in problem["questions"]:

            answer = request.form.get(question_id)

            if answer not in ["yes", "no"]:

                return "Please answer all questions.", 400

            answers[question_id] = answer

        results = analyze_problem(category, answers)

        return render_template(
            "result.html",
            problem=problem,
            results=results
        )

    return render_template(
        "diagnosis.html",
        problem=problem,
        category=category
    )


if __name__ == "__main__":

    app.run(debug=True)