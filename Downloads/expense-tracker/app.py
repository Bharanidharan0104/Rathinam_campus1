
from flask import Flask, request, redirect
from datetime import date
from html import escape

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "").strip()
        expense_date = request.form.get("date", "").strip()

        try:
            amount = float(amount)

            if title and category and expense_date and amount > 0:
                expenses.append({
                    "title": title,
                    "amount": amount,
                    "category": category,
                    "date": expense_date
                })

        except ValueError:
            pass

        return redirect("/")

    total = sum(item["amount"] for item in expenses)

    items = ""

    for index, expense in enumerate(expenses):

        items += f"""
        <tr>
            <td>{escape(expense['title'])}</td>
            <td>{escape(expense['category'])}</td>
            <td>₹{expense['amount']:.2f}</td>
            <td>{escape(expense['date'])}</td>
            <td>
                <form action="/delete/{index}" method="POST">
                    <button class="delete">Delete</button>
                </form>
            </td>
        </tr>
        """

    categories = {}

    for expense in expenses:
        category = expense["category"]

        if category not in categories:
            categories[category] = 0

        categories[category] += expense["amount"]

    category_summary = ""

    for category, amount in categories.items():
        category_summary += f"""
        <li>{escape(category)}: ₹{amount:.2f}</li>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Expense Tracker</title>

        <style>
            body {{
                font-family: Arial;
                background: #f3f4f6;
                margin: 40px;
            }}

            .container {{
                max-width: 900px;
                margin: auto;
                background: white;
                padding: 25px;
                border-radius: 12px;
            }}

            h1 {{
                color: #2563eb;
                text-align: center;
            }}

            input, select {{
                padding: 10px;
                margin: 7px 0;
                width: 95%;
            }}

            button {{
                background: #2563eb;
                color: white;
                border: none;
                padding: 10px 18px;
                cursor: pointer;
                border-radius: 5px;
            }}

            .delete {{
                background: #dc2626;
            }}

            .total {{
                background: #dbeafe;
                padding: 15px;
                margin: 20px 0;
                border-radius: 8px;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}

            th {{
                background: #2563eb;
                color: white;
            }}
        </style>
    </head>

    <body>

    <div class="container">

        <h1>My Expense Tracker</h1>

        <h2>Add New Expense</h2>

        <form method="POST">

            <input type="text"
                   name="title"
                   placeholder="Expense Name"
                   required>

            <input type="number"
                   name="amount"
                   placeholder="Amount in Rupees"
                   min="0.01"
                   step="0.01"
                   required>

            <select name="category" required>
                <option value="">Select Category</option>
                <option>Food</option>
                <option>Travel</option>
                <option>Shopping</option>
                <option>Education</option>
                <option>Entertainment</option>
                <option>Others</option>
            </select>

            <input type="date"
                   name="date"
                   value="{date.today()}"
                   required>

            <button type="submit">Add Expense</button>

        </form>

        <div class="total">
            <h2>Total Expenses: ₹{total:.2f}</h2>
            <p>Number of Expenses: {len(expenses)}</p>
        </div>

        <h2>Expense History</h2>

        <table>
            <tr>
                <th>Name</th>
                <th>Category</th>
                <th>Amount</th>
                <th>Date</th>
                <th>Action</th>
            </tr>

            {items}

        </table>

        <h2>Category-wise Summary</h2>

        <ul>
            {category_summary}
        </ul>

    </div>

    </body>
    </html>
    """


@app.route("/delete/<int:index>", methods=["POST"])
def delete_expense(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
