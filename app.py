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


def analyze_problem(category, answers):

    if category == "boot":

        if answers["q1"] == "no":
            return (
                "POWER SUPPLY OR CONNECTION PROBLEM",
                "The computer may not be receiving electrical power correctly. Possible causes include a disconnected power cable, a faulty electrical outlet, a damaged charger or an internal hardware failure. Check the power indicators and connections to identify the source of the problem.",
                [
                    "Step 1: Make sure the power cable or laptop charger is firmly connected to the computer and electrical outlet.",
                    "Step 2: Test the electrical outlet using another suitable device.",
                    "Step 3: Check whether the charging indicator appears when the power adapter is connected.",
                    "Step 4: Disconnect unnecessary external devices and try turning on the computer again.",
                    "Step 5: Inspect the power cable and adapter for visible damage. Do not use damaged equipment.",
                    "Step 6: If the computer remains unresponsive, contact a qualified technician for hardware inspection.",
                    "Expected Result: The computer should receive power and start normally.",
                    "- SOURCE : DELL -"
                ]
            )

        if answers["q3"] == "yes":
            return (
                "UNEXPECTED RESTART PROBLEM",
                "The computer restarts without the user's command. Possible causes include overheating, unstable power delivery, incompatible drivers, Windows system errors or hardware problems. Observe when the restart occurs and whether an error message appears.",
                [
                    "Step 1: Check whether the computer becomes unusually hot before restarting.",
                    "Step 2: Make sure that ventilation openings are not blocked.",
                    "Step 3: Open Windows Update and check for available system updates.",
                    "Step 4: Check whether recently installed applications or drivers are causing instability.",
                    "Step 5: Record any error message or stop code displayed before the restart.",
                    "Step 6: Run the manufacturer's hardware diagnostic tools if the problem continues.",
                    "Step 7: Contact technical support if unexpected restarts persist.",
                    "Expected Result: The computer should operate without unexpected restarts.",
                    "- SOURCE : MICROSOFT / DELL -"
                ]
            )

        if answers["q2"] == "yes":
            return (
                "POSSIBLE HARDWARE WARNING",
                "Unusual sounds during startup may indicate a mechanical or cooling-related hardware problem. Possible causes include a faulty fan, a loose component or another hardware malfunction. The timing and type of sound can help identify the possible cause.",
                [
                    "Step 1: Identify when the unusual sound occurs.",
                    "Step 2: Check whether the sound continues after Windows starts.",
                    "Step 3: Observe whether the computer becomes unusually hot.",
                    "Step 4: Check for hardware warning messages during startup.",
                    "Step 5: Use the manufacturer's official diagnostic tools when available.",
                    "Step 6: If grinding or rattling sounds continue, contact a qualified technician.",
                    "Expected Result: The computer should start without abnormal hardware sounds.",
                    "- SOURCE : DELL -"
                ]
            )

        return (
            "WINDOWS STARTUP FAILURE",
            "The computer receives power, but Windows may not complete the startup process. Possible causes include damaged system files, corrupted boot configuration, incompatible drivers or interrupted updates. Observe where the startup process stops and check for error messages.",
            [
                "Step 1: Disconnect unnecessary external USB devices.",
                "Step 2: Restart the computer and check whether Windows loads correctly.",
                "Step 3: If Windows cannot start, access the Windows Recovery Environment.",
                "Step 4: Select Troubleshoot, then Advanced options.",
                "Step 5: Choose Startup Repair.",
                "Step 6: Select the Windows installation if requested.",
                "Step 7: Allow Windows to diagnose and attempt to repair startup problems.",
                "Step 8: Restart the computer and check whether Windows starts normally.",
                "Expected Result: Windows should complete startup and display the desktop.",
                "- SOURCE : MICROSOFT -"
            ]
        )

    elif category == "screen":

        if answers["q1"] == "yes":
            return (
                "BLACK SCREEN PROBLEM",
                "The computer may be running while the display remains black. Possible causes include a disconnected display cable, incorrect display output, graphics driver problems or a hardware failure. Check the computer's power indicators and determine whether the problem affects an external monitor as well.",
                [
                    "Step 1: Make sure that the monitor is turned on and connected to a working power source.",
                    "Step 2: Check that the display cable is firmly connected at both ends.",
                    "Step 3: Verify that the monitor uses the correct input source, such as HDMI or DisplayPort.",
                    "Step 4: Press Windows + Ctrl + Shift + B to reset the graphics driver.",
                    "Step 5: Press Windows + P and check the available display output modes.",
                    "Step 6: Press Ctrl + Shift + Esc to check whether Task Manager opens.",
                    "Step 7: If the problem continues, test another compatible display.",
                    "Expected Result: The display should show the Windows desktop normally.",
                    "- SOURCE : MICROSOFT / DELL -"
                ]
            )

        if answers["q2"] == "yes":
            return (
                "SCREEN FLICKERING",
                "The display repeatedly flashes or blinks during normal operation. Possible causes include an incompatible application, an outdated graphics driver or display configuration problems. Task Manager can help determine whether the issue is related to a driver or an application.",
                [
                    "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                    "Step 2: Observe whether Task Manager also flickers.",
                    "Step 3: If Task Manager flickers, open Device Manager.",
                    "Step 4: Expand Display adapters and locate the graphics adapter.",
                    "Step 5: Check for an appropriate graphics driver update through Windows Update or the manufacturer's official support service.",
                    "Step 6: If the problem started after a driver update, check whether Roll Back Driver is available.",
                    "Step 7: If Task Manager does not flicker, check for incompatible applications.",
                    "Expected Result: The screen should display images without repeated flickering.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        if answers["q3"] == "yes":
            return (
                "DISPLAY ERROR",
                "The computer displays an error related to graphics, screen resolution or an external monitor. Possible causes include incompatible drivers, unsupported resolution settings or display connection problems. Record the exact error message before attempting repairs.",
                [
                    "Step 1: Write down the exact error message displayed on the screen.",
                    "Step 2: Check that the display cable is properly connected.",
                    "Step 3: Open Settings, then System, then Display.",
                    "Step 4: Select the resolution marked Recommended when available.",
                    "Step 5: Open Device Manager and expand Display adapters.",
                    "Step 6: Check the graphics adapter status and look for available driver updates.",
                    "Step 7: Restart the computer and check whether the error disappears.",
                    "Expected Result: The display should operate with the correct resolution and without graphics-related errors.",
                    "- SOURCE : MICROSOFT / DELL -"
                ]
            )

        return (
            "DISPLAY CONFIGURATION PROBLEM",
            "The screen may be using an incorrect resolution, display mode or monitor selection. This may cause an unusual display appearance or prevent an external monitor from displaying correctly.",
            [
                "Step 1: Open Settings, then System, then Display.",
                "Step 2: Check the current display resolution.",
                "Step 3: Select the resolution marked Recommended when available.",
                "Step 4: Check the Multiple displays section if an external monitor is connected.",
                "Step 5: Press Windows + P to review the available display modes.",
                "Step 6: Select the appropriate display mode.",
                "Expected Result: The screen should display correctly using the appropriate configuration.",
                "- SOURCE : MICROSOFT -"
            ]
        )

    elif category == "slow":

        count = sum(value == "yes" for value in answers.values())

        if count >= 2:
            return (
                "SYSTEM PERFORMANCE PROBLEM",
                "Several performance symptoms are present. Possible causes include excessive background activity, high CPU or memory usage, insufficient storage space or hardware limitations. Task Manager can help identify applications consuming excessive system resources.",
                [
                    "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                    "Step 2: Select Processes and examine CPU, Memory and Disk usage.",
                    "Step 3: Identify applications consuming unusually high system resources.",
                    "Step 4: Close applications that are not currently needed.",
                    "Step 5: Open Settings, then System, then Storage.",
                    "Step 6: Review temporary files and remove only unnecessary items.",
                    "Step 7: Open Task Manager and select Startup apps.",
                    "Step 8: Disable applications that do not need to start automatically.",
                    "Step 9: Restart the computer and check its performance.",
                    "Expected Result: The computer should respond more smoothly during normal use.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        if answers["q1"] == "yes":
            return (
                "SLOW STARTUP",
                "Windows takes an unusually long time to reach the desktop. Possible causes include too many startup applications, background processes, pending updates or storage limitations. Startup applications can increase the time required to load Windows.",
                [
                    "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                    "Step 2: Select Startup apps.",
                    "Step 3: Review the applications that start automatically with Windows.",
                    "Step 4: Identify applications that are not necessary during startup.",
                    "Step 5: Right-click an unnecessary application and select Disable.",
                    "Step 6: Do not disable important system or security components.",
                    "Step 7: Check Windows Update for available updates.",
                    "Step 8: Restart the computer and compare the startup time.",
                    "Expected Result: Windows should reach the desktop more quickly.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        if answers["q2"] == "yes":
            return (
                "APPLICATION FREEZING",
                "An application frequently stops responding. Possible causes include high CPU or memory usage, software errors, incompatible applications or insufficient system resources. Determine whether one application or several applications are affected.",
                [
                    "Step 1: Press Ctrl + Shift + Esc to open Task Manager.",
                    "Step 2: Select Processes and locate the affected application.",
                    "Step 3: Check its CPU and Memory usage.",
                    "Step 4: If the application remains unresponsive, select it and choose End task.",
                    "Step 5: Remember that ending a task may cause unsaved changes to be lost.",
                    "Step 6: Restart the application.",
                    "Step 7: Check for application updates from its official developer.",
                    "Step 8: Close unnecessary applications if system resources are limited.",
                    "Expected Result: The application should respond normally without repeatedly freezing.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        if answers["q3"] == "yes":
            return (
                "LOW SYSTEM PERFORMANCE",
                "The computer responds slowly when opening simple programs. Possible causes include high resource usage, insufficient free storage, background applications or storage limitations. CPU, memory and disk usage should be checked.",
                [
                    "Step 1: Open Task Manager using Ctrl + Shift + Esc.",
                    "Step 2: Check CPU, Memory and Disk usage.",
                    "Step 3: Close unnecessary applications.",
                    "Step 4: Open Settings, then System, then Storage.",
                    "Step 5: Review temporary files and remove unnecessary items.",
                    "Step 6: Uninstall applications that are no longer needed through Windows Settings.",
                    "Step 7: Check Windows Update for available updates.",
                    "Step 8: Restart the computer and test performance.",
                    "Expected Result: Applications should open more smoothly during normal use.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        return (
            "NO CLEAR PERFORMANCE ISSUE",
            "Your answers do not indicate a specific performance problem. However, monitoring system resources and available storage can help maintain normal operation.",
            [
                "Step 1: Keep Windows updated when updates are available.",
                "Step 2: Monitor CPU and Memory usage using Task Manager.",
                "Step 3: Check available storage space regularly.",
                "Step 4: Review unnecessary startup applications.",
                "Step 5: Observe whether performance symptoms appear during normal use.",
                "Expected Result: The computer should maintain stable performance.",
                "- SOURCE : MICROSOFT -"
            ]
        )

    elif category == "overheating":

        if answers["q3"] == "yes":
            return (
                "POSSIBLE THERMAL SHUTDOWN",
                "The computer shuts down unexpectedly. Excessive temperature may be responsible, but power supply or battery problems can also cause unexpected shutdowns. Check whether the computer becomes unusually hot before shutting down.",
                [
                    "Step 1: Stop demanding tasks if the computer becomes excessively hot.",
                    "Step 2: Allow the computer to cool down.",
                    "Step 3: Place it on a hard, flat surface.",
                    "Step 4: Make sure ventilation openings are not blocked.",
                    "Step 5: Use the manufacturer's official hardware diagnostic tools when available.",
                    "Step 6: If unexpected shutdowns continue, contact a qualified technician.",
                    "Expected Result: The computer should remain powered on during normal operation.",
                    "- SOURCE : DELL -"
                ]
            )

        if answers["q1"] == "yes" and answers["q2"] == "yes":
            return (
                "COOLING SYSTEM PROBLEM",
                "The computer becomes unusually hot while the cooling fan produces excessive noise. Possible causes include obstructed ventilation, dust accumulation, high processor usage or a faulty cooling fan.",
                [
                    "Step 1: Place the computer on a hard, flat surface.",
                    "Step 2: Make sure ventilation openings are not covered.",
                    "Step 3: Keep the computer away from direct sunlight and excessive environmental heat.",
                    "Step 4: Open Task Manager and check whether applications are using excessive CPU resources.",
                    "Step 5: Close unnecessary demanding applications.",
                    "Step 6: If overheating and abnormal fan noise continue, contact a qualified technician.",
                    "Expected Result: The cooling system should maintain a more stable operating temperature.",
                    "- SOURCE : DELL -"
                ]
            )

        if answers["q1"] == "yes":
            return (
                "HIGH COMPUTER TEMPERATURE",
                "The computer becomes unusually hot during operation. Possible causes include blocked ventilation openings, demanding applications, dust accumulation or cooling system problems.",
                [
                    "Step 1: Place the computer on a hard, flat surface.",
                    "Step 2: Make sure ventilation openings are not blocked.",
                    "Step 3: Keep the computer away from direct sunlight.",
                    "Step 4: Close applications that are consuming excessive CPU or GPU resources.",
                    "Step 5: Allow the computer to cool down if it becomes excessively hot.",
                    "Step 6: Use the manufacturer's diagnostic tools to check cooling performance when available.",
                    "Step 7: Contact technical support if overheating continues.",
                    "Expected Result: The computer should maintain a more stable operating temperature.",
                    "- SOURCE : DELL -"
                ]
            )

        if answers["q2"] == "yes":
            return (
                "COOLING FAN NOISE",
                "The cooling fan produces unusually loud or continuous noise. Possible causes include high CPU usage, blocked air vents, dust accumulation or a mechanical fan problem.",
                [
                    "Step 1: Open Task Manager and review CPU usage.",
                    "Step 2: Close unnecessary applications that consume excessive resources.",
                    "Step 3: Place the computer on a hard, flat surface.",
                    "Step 4: Make sure ventilation openings remain clear.",
                    "Step 5: Use the manufacturer's official fan diagnostic tool when available.",
                    "Step 6: If the fan makes grinding or rattling sounds, contact a qualified technician.",
                    "Expected Result: The fan should operate without abnormal mechanical noise.",
                    "- SOURCE : DELL -"
                ]
            )

        return (
            "NO CLEAR OVERHEATING ISSUE",
            "Your answers do not indicate a clear overheating problem. Normal computer operation can generate heat, especially during demanding tasks. Monitoring fan activity and ventilation can help identify future problems.",
            [
                "Step 1: Keep ventilation openings unobstructed.",
                "Step 2: Place the computer on a suitable hard surface.",
                "Step 3: Avoid exposing the computer to excessive heat.",
                "Step 4: Monitor fan behavior during normal operation.",
                "Step 5: Use the manufacturer's diagnostic tools if unusual symptoms appear.",
                "Expected Result: The computer should maintain normal cooling behavior.",
                "- SOURCE : DELL -"
            ]
        )

    elif category == "network":

        if answers["q1"] == "no":
            return (
                "WI-FI DETECTION PROBLEM",
                "The computer cannot detect available wireless networks. Possible causes include disabled Airplane Mode settings, a disabled wireless adapter, a driver problem or a hardware issue.",
                [
                    "Step 1: Open Settings and select Network & Internet.",
                    "Step 2: Make sure Airplane Mode is turned off.",
                    "Step 3: Make sure Wi-Fi is enabled.",
                    "Step 4: Open Device Manager.",
                    "Step 5: Expand Network adapters.",
                    "Step 6: Locate the wireless network adapter.",
                    "Step 7: If it is disabled, right-click it and select Enable device.",
                    "Step 8: Check for an appropriate driver update through Windows Update or the manufacturer's official support service.",
                    "Step 9: Restart the computer and check whether wireless networks appear.",
                    "Expected Result: The computer should detect available Wi-Fi networks.",
                    "- SOURCE : MICROSOFT / DELL -"
                ]
            )

        if answers["q2"] == "yes":
            return (
                "CONNECTED WITHOUT INTERNET",
                "The computer connects to Wi-Fi but cannot access websites or online services. Possible causes include router problems, an Internet Service Provider outage, incorrect network configuration or DNS problems.",
                [
                    "Step 1: Check whether the computer is connected to the correct Wi-Fi network.",
                    "Step 2: Try opening more than one website.",
                    "Step 3: Connect another device to the same wireless network.",
                    "Step 4: If other devices also have no internet, restart the router using its normal restart procedure.",
                    "Step 5: Disconnect from the Wi-Fi network and reconnect using the correct password.",
                    "Step 6: Run the Windows network troubleshooter if available.",
                    "Step 7: If the problem affects all connected devices, contact your Internet Service Provider.",
                    "Expected Result: The computer should regain internet access.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        if answers["q3"] == "yes":
            return (
                "UNSTABLE NETWORK CONNECTION",
                "The Wi-Fi connection repeatedly disconnects or becomes unstable. Possible causes include weak wireless signal, physical obstacles, router problems, wireless interference or network adapter driver issues.",
                [
                    "Step 1: Move the computer closer to the wireless router.",
                    "Step 2: Avoid physical obstacles that may weaken the wireless signal.",
                    "Step 3: Restart the router and allow it to reconnect to the internet.",
                    "Step 4: Test the connection using another device.",
                    "Step 5: If the problem affects only the computer, open Device Manager.",
                    "Step 6: Expand Network adapters and locate the wireless adapter.",
                    "Step 7: Check for an appropriate network driver update through Windows Update or the manufacturer's support service.",
                    "Step 8: If several devices disconnect, contact your Internet Service Provider.",
                    "Expected Result: The Wi-Fi connection should remain stable during normal use.",
                    "- SOURCE : MICROSOFT -"
                ]
            )

        return (
            "NO CLEAR NETWORK PROBLEM",
            "Your answers do not indicate a specific network problem. The wireless connection appears to be operating normally based on the information provided.",
            [
                "Step 1: Make sure Wi-Fi remains enabled.",
                "Step 2: Keep the computer within a suitable distance from the router.",
                "Step 3: Check for network adapter driver updates when necessary.",
                "Step 4: Restart the router if connection problems appear.",
                "Step 5: Monitor whether other devices experience similar network problems.",
                "Expected Result: The network connection should remain available during normal use.",
                "- SOURCE : MICROSOFT -"
            ]
        )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/questions")
def questions():
    return render_template("questions.html")


@app.route("/diagnose/<category>", methods=["GET", "POST"])
def diagnose(category):

    problem = categories.get(category)

   

    if request.method == "POST":

        answers = {}

        for question_id, question_text in problem["questions"]:

            answer = request.form.get(question_id)

            if answer not in ["yes", "no"]:
                return "Please answer all questions.", 400

            answers[question_id] = answer

        result = analyze_problem(category, answers)

        return render_template(
            "result.html",
            problem=problem,
            result=result
        )

    return render_template(
        "diagnosis.html",
        problem=problem,
        category=category
    )


if __name__ == "__main__":
    app.run(debug=True)