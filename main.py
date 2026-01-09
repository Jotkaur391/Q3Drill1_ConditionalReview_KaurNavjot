from pyscript import document, display

# Function to compute the average of two quiz scores
def compute_average(event):
    num1 = float(document.getElementById("input1").value or 0)
    num2 = float(document.getElementById("input2").value or 0)

    average = (num1 + num2) / 2  # formula for average

    # if-else condition for Passed / Failed
    if average >= 75:
        result = "✅ Passed"
    else:
        result = "❌ Failed"

    message = f"Average: {average:.2f} {result}"
    display(message, target="output1")
