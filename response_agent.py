
def generate_response(priority):

    if priority == "High":
        return [
            "Request urgent human assessment.",
            "Verify whether rescue assistance is needed.",
            "Check road accessibility using reliable local information."
        ]

    elif priority == "Medium":
        return [
            "Arrange further field assessment.",
            "Verify the condition of nearby roads.",
            "Continue monitoring the reported area."
        ]

    else:
        return [
            "Continue monitoring the available information.",
            "Verify conditions if new reports arrive.",
            "Update the assessment when more data is available."
        ]
