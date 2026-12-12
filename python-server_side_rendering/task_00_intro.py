#!/usr/bin/python3
"""Generate invitation files from a template."""


def generate_invitations(template, attendees):
    """Create one output_X.txt file for each attendee."""
    if not isinstance(template, str):
        print("Error: template must be a string.")
        return

    if not isinstance(attendees, list):
        print("Error: attendees must be a list of dictionaries.")
        return

    for attendee in attendees:
        if not isinstance(attendee, dict):
            print("Error: attendees must be a list of dictionaries.")
            return

    if template == "":
        print("Template is empty, no output files generated.")
        return

    if len(attendees) == 0:
        print("No data provided, no output files generated.")
        return

    keys = ["name", "event_title", "event_date", "event_location"]
    number = 1

    for attendee in attendees:
        text = template
        for key in keys:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            text = text.replace("{" + key + "}", str(value))

        filename = "output_" + str(number) + ".txt"
        try:
            with open(filename, "w") as file:
                file.write(text)
        except OSError as error:
            print("Error: could not write " + filename + ": " + str(error))
        number += 1
