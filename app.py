from flask import Flask, request, render_template
import re

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def binary_to_decimal():
    result = None
    error = None

    if request.method == 'POST':
        binary_input = request.form.get('binary')

        # Validate input
        if not binary_input:
            error = "Please enter a binary number"
        elif not re.match(r'^[01]+$', binary_input):
            error = "Invalid binary number. Please enter only 0s and 1s."
        else:
            try:
                decimal_output = int(binary_input, 2)
                result = f"Decimal: {decimal_output}"
            except ValueError:
                error = "Invalid binary number"

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)