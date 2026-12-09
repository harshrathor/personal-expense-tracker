import tkinter as tk
from tkinter import ttk, messagebox
from database import session
from models import Expense
from datetime import date

import matplotlib.pyplot as plt


# ==========================================
# 1. COLORS
# ==========================================

BG = "#F4F7FB"
WHITE = "#FFFFFF"
NAVY = "#172554"
BLUE = "#2563EB"
LIGHT_BLUE = "#EFF6FF"
GREEN = "#16A34A"
RED = "#DC2626"
GRAY = "#64748B"
TEXT = "#1E293B"
BORDER = "#E2E8F0"


# ==========================================
# 2. MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("Personal Expense Tracker")
root.geometry("1250x780")
root.minsize(1050, 680)
root.configure(bg=BG)


# ==========================================
# 3. STYLE
# ==========================================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT,
    rowheight=34,
    fieldbackground=WHITE,
    font=("Arial", 10),
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background=LIGHT_BLUE,
    foreground=NAVY,
    font=("Arial", 10, "bold"),
    relief="flat",
    padding=10
)

style.map(
    "Treeview",
    background=[("selected", "#DBEAFE")],
    foreground=[("selected", NAVY)]
)


# ==========================================
# 4. MAIN LAYOUT
# ==========================================

main_container = tk.Frame(root, bg=BG)
main_container.pack(fill="both", expand=True)


# ==========================================
# 5. LEFT SIDEBAR
# ==========================================

sidebar = tk.Frame(
    main_container,
    bg=NAVY,
    width=225
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


logo = tk.Label(
    sidebar,
    text="MY FINANCE",
    font=("Arial", 20, "bold"),
    bg=NAVY,
    fg=WHITE
)

logo.pack(pady=(35, 5))


subtitle = tk.Label(
    sidebar,
    text="EXPENSE MANAGER",
    font=("Arial", 9),
    bg=NAVY,
    fg="#93C5FD"
)

subtitle.pack(pady=(0, 35))


# ==========================================
# 6. CONTENT AREA
# ==========================================

content = tk.Frame(
    main_container,
    bg=BG
)

content.pack(
    side="left",
    fill="both",
    expand=True
)


# ==========================================
# 7. HEADER
# ==========================================

header = tk.Frame(content, bg=WHITE, height=75)

header.pack(fill="x")
header.pack_propagate(False)


page_title = tk.Label(
    header,
    text="Dashboard",
    font=("Arial", 22, "bold"),
    bg=WHITE,
    fg=NAVY
)

page_title.pack(side="left", padx=30, pady=20)


today_label = tk.Label(
    header,
    text=str(date.today()),
    font=("Arial", 10),
    bg=WHITE,
    fg=GRAY
)

today_label.pack(side="right", padx=30)


# ==========================================
# 8. DASHBOARD BODY
# ==========================================

body = tk.Frame(content, bg=BG)

body.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


# ==========================================
# 9. SUMMARY CARDS
# ==========================================

summary_frame = tk.Frame(body, bg=BG)

summary_frame.pack(fill="x", pady=(0, 20))


def create_card(parent, heading, color):

    card = tk.Frame(
        parent,
        bg=WHITE,
        padx=20,
        pady=18,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=6
    )

    tk.Label(
        card,
        text=heading,
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=GRAY
    ).pack(anchor="w")

    value = tk.Label(
        card,
        text="Rs. 0.00",
        font=("Arial", 21, "bold"),
        bg=WHITE,
        fg=color
    )

    value.pack(anchor="w", pady=(12, 0))

    return value


total_card = create_card(
    summary_frame,
    "TOTAL EXPENSES",
    BLUE
)

count_card = create_card(
    summary_frame,
    "TOTAL TRANSACTIONS",
    GREEN
)

average_card = create_card(
    summary_frame,
    "AVERAGE EXPENSE",
    NAVY
)


# ==========================================
# 10. EXPENSE FORM
# ==========================================

form_card = tk.LabelFrame(
    body,
    text="  Add / Update Expense  ",
    font=("Arial", 11, "bold"),
    bg=WHITE,
    fg=NAVY,
    padx=15,
    pady=15
)

form_card.pack(fill="x", pady=(0, 18))


tk.Label(
    form_card,
    text="Expense Title",
    bg=WHITE,
    fg=TEXT
).grid(row=0, column=0, padx=8, pady=8, sticky="w")


title_entry = tk.Entry(
    form_card,
    width=22,
    font=("Arial", 11),
    relief="solid",
    bd=1
)

title_entry.grid(row=1, column=0, padx=8, pady=5)


tk.Label(
    form_card,
    text="Category",
    bg=WHITE,
    fg=TEXT
).grid(row=0, column=1, padx=8, pady=8, sticky="w")


category_entry = ttk.Combobox(
    form_card,
    values=[
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Entertainment",
        "Other"
    ],
    width=20,
    state="readonly"
)

category_entry.grid(row=1, column=1, padx=8, pady=5)


tk.Label(
    form_card,
    text="Amount (Rs.)",
    bg=WHITE,
    fg=TEXT
).grid(row=0, column=2, padx=8, pady=8, sticky="w")


amount_entry = tk.Entry(
    form_card,
    width=18,
    font=("Arial", 11),
    relief="solid",
    bd=1
)

amount_entry.grid(row=1, column=2, padx=8, pady=5)


# ==========================================
# 11. BUTTON HELPER
# ==========================================

def create_button(parent, text, command, color):

    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=9
    )


# ==========================================
# 12. ACTION BUTTON FRAME
# ==========================================

# Pack this frame before the table so the buttons stay visible.
action_frame = tk.Frame(body, bg=BG)
action_frame.pack(fill="x", pady=12)


# ==========================================
# 13. TABLE SECTION
# ==========================================

table_card = tk.Frame(
    body,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)

table_card.pack(
    fill="both",
    expand=True
)


table_header = tk.Frame(table_card, bg=WHITE)
table_header.pack(fill="x", padx=15, pady=12)


tk.Label(
    table_header,
    text="Recent Transactions",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=NAVY
).pack(side="left")


search_entry = tk.Entry(
    table_header,
    width=22,
    font=("Arial", 10),
    relief="solid",
    bd=1
)

search_entry.pack(side="right", padx=5)


columns = (
    "ID",
    "Title",
    "Category",
    "Amount",
    "Date"
)


table = ttk.Treeview(
    table_card,
    columns=columns,
    show="headings",
    height=9
)


for col in columns:

    table.heading(col, text=col)

    table.column(
        col,
        width=140,
        anchor="center"
    )


table.pack(
    fill="both",
    expand=True,
    padx=15,
    pady=10
)


# ==========================================
# 13. CLEAR FIELDS
# ==========================================

def clear_fields():

    title_entry.delete(0, tk.END)
    category_entry.set("")
    amount_entry.delete(0, tk.END)

    table.selection_remove(table.selection())


# ==========================================
# 14. UPDATE DASHBOARD
# ==========================================

def update_dashboard(expenses=None):

    if expenses is None:

        expenses = session.query(Expense).all()

    total = sum(float(e.amount) for e in expenses)

    count = len(expenses)

    average = total / count if count else 0

    total_card.config(
        text=f"Rs. {total:,.2f}"
    )

    count_card.config(
        text=str(count)
    )

    average_card.config(
        text=f"Rs. {average:,.2f}"
    )


# ==========================================
# 15. SHOW EXPENSES
# ==========================================

def show_expenses():

    for row in table.get_children():
        table.delete(row)

    expenses = session.query(Expense).order_by(
        Expense.id.desc()
    ).all()

    for expense in expenses:

        table.insert(
            "",
            tk.END,
            values=(
                expense.id,
                expense.title,
                expense.category,
                expense.amount,
                expense.date
            )
        )

    update_dashboard(expenses)


# ==========================================
# 16. ADD EXPENSE
# ==========================================

def add_expense():

    title = title_entry.get().strip()
    category = category_entry.get()
    amount_text = amount_entry.get().strip()

    if not title or not category or not amount_text:

        messagebox.showerror(
            "Validation Error",
            "Please fill all fields"
        )

        return

    try:

        amount = float(amount_text)

        if amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Validation Error",
            "Enter a valid positive amount"
        )

        return

    expense = Expense(
        title=title,
        category=category,
        amount=amount,
        date=str(date.today())
    )

    try:

        session.add(expense)
        session.commit()

        show_expenses()
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Expense added successfully!"
        )

    except Exception as error:

        session.rollback()

        messagebox.showerror(
            "Database Error",
            str(error)
        )


# ==========================================
# 17. SELECT EXPENSE
# ==========================================

def select_expense(event):

    selected = table.selection()

    if not selected:
        return

    values = table.item(selected[0])["values"]

    title_entry.delete(0, tk.END)
    title_entry.insert(0, values[1])

    category_entry.set(values[2])

    amount_entry.delete(0, tk.END)
    amount_entry.insert(0, values[3])


table.bind(
    "<<TreeviewSelect>>",
    select_expense
)


# ==========================================
# 18. UPDATE EXPENSE
# ==========================================

def update_expense():

    selected = table.selection()

    if not selected:

        messagebox.showerror(
            "Error",
            "Select an expense first"
        )

        return

    expense_id = table.item(selected[0])["values"][0]

    expense = session.query(Expense).filter_by(
        id=expense_id
    ).first()

    if not expense:
        return

    title = title_entry.get().strip()
    category = category_entry.get()

    try:

        amount = float(amount_entry.get())

        if not title or not category or amount <= 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Validation Error",
            "Enter valid details"
        )

        return

    try:

        expense.title = title
        expense.category = category
        expense.amount = amount

        session.commit()

        show_expenses()
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Expense updated successfully!"
        )

    except Exception as error:

        session.rollback()

        messagebox.showerror(
            "Database Error",
            str(error)
        )


# ==========================================
# 19. DELETE EXPENSE
# ==========================================

def delete_expense():

    selected = table.selection()

    if not selected:

        messagebox.showerror(
            "Error",
            "Select an expense first"
        )

        return

    expense_id = table.item(selected[0])["values"][0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Do you want to delete this expense?"
    )

    if not confirm:
        return

    expense = session.query(Expense).filter_by(
        id=expense_id
    ).first()

    if expense:

        try:

            session.delete(expense)
            session.commit()

            show_expenses()
            clear_fields()

            messagebox.showinfo(
                "Success",
                "Expense deleted successfully!"
            )

        except Exception as error:

            session.rollback()

            messagebox.showerror(
                "Database Error",
                str(error)
            )


# ==========================================
# 20. SEARCH EXPENSE
# ==========================================

def search_expenses():

    keyword = search_entry.get().strip()

    if not keyword:

        show_expenses()
        return

    expenses = session.query(Expense).filter(
        (Expense.title.ilike(f"%{keyword}%")) |
        (Expense.category.ilike(f"%{keyword}%"))
    ).order_by(
        Expense.id.desc()
    ).all()

    for row in table.get_children():
        table.delete(row)

    for expense in expenses:

        table.insert(
            "",
            tk.END,
            values=(
                expense.id,
                expense.title,
                expense.category,
                expense.amount,
                expense.date
            )
        )

    update_dashboard(expenses)


# ==========================================
# 21. CATEGORY ANALYSIS
# ==========================================

def category_analysis():

    expenses = session.query(Expense).all()

    if not expenses:

        messagebox.showinfo(
            "Analysis",
            "No expense data available"
        )

        return

    categories = {}

    for expense in expenses:

        categories[expense.category] = (
            categories.get(expense.category, 0)
            + float(expense.amount)
        )

    chart_window = tk.Toplevel(root)

    chart_window.title("Expense Analytics")
    chart_window.geometry("900x550")
    chart_window.configure(bg=WHITE)

    tk.Label(
        chart_window,
        text="CATEGORY-WISE EXPENSE ANALYSIS",
        font=("Arial", 17, "bold"),
        bg=WHITE,
        fg=NAVY
    ).pack(pady=15)

    figure, axes = plt.subplots(1, 2, figsize=(9, 4))

    figure.patch.set_facecolor(WHITE)

    axes[0].pie(
        categories.values(),
        labels=categories.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    axes[0].set_title("Expense Distribution")

    axes[1].bar(
        categories.keys(),
        categories.values()
    )

    axes[1].set_title("Category Comparison")
    axes[1].set_ylabel("Amount (Rs.)")

    figure.tight_layout()

    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    canvas = FigureCanvasTkAgg(
        figure,
        master=chart_window
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )


# ==========================================
# 22. SIDEBAR NAVIGATION
# ==========================================

def set_page(title):

    page_title.config(text=title)


def sidebar_button(text, command):

    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=NAVY,
        fg=WHITE,
        activebackground="#1D4ED8",
        activeforeground=WHITE,
        font=("Arial", 11, "bold"),
        anchor="w",
        relief="flat",
        cursor="hand2",
        padx=25,
        pady=14
    )

    button.pack(fill="x", pady=3)

    return button


sidebar_button(
    "▣   Dashboard",
    lambda: [set_page("Dashboard"), show_expenses()]
)

sidebar_button(
    "▤   Transactions",
    lambda: set_page("Transactions")
)

sidebar_button(
    "◉   Analytics",
    lambda: [set_page("Analytics"), category_analysis()]
)

sidebar_button(
    "↻   Refresh Data",
    lambda: [show_expenses(), clear_fields()]
)

sidebar_button(
    "✕   Exit",
    root.destroy
)


# ==========================================
# 23. ACTION BUTTONS
# ==========================================

create_button(
    action_frame,
    "Add Expense",
    add_expense,
    BLUE
).pack(side="left", padx=5)


create_button(
    action_frame,
    "Update",
    update_expense,
    "#D97706"
).pack(side="left", padx=5)


create_button(
    action_frame,
    "Delete",
    delete_expense,
    RED
).pack(side="left", padx=5)


create_button(
    action_frame,
    "Clear",
    clear_fields,
    GRAY
).pack(side="left", padx=5)


create_button(
    action_frame,
    "Search",
    search_expenses,
    GREEN
).pack(side="right", padx=5)


# ==========================================
# 24. INITIAL LOAD
# ==========================================

show_expenses()


# ==========================================
# 25. START APPLICATION
# ==========================================

def close_application():

    session.close()
    plt.close("all")
    root.destroy()


root.protocol(
    "WM_DELETE_WINDOW",
    close_application
)

root.mainloop()

