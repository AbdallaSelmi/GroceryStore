# 🛒 Smart Grocery Store (OOP Project)

A Python project developed during my **Object-Oriented Programming course**.  
It simulates a simple grocery shopping experience, combining **OOP principles** with a **Tkinter-based GUI**.  

---

## 📖 Overview
This project models a **Smart Grocery Store system** where users can:
- Browse and select items.
- Add/remove them from a shopping cart.
- View the total cost.
- Generate a receipt with a unique order ID.

The system is split into two parts:
1. **Backend logic (OOP)** → Implemented in `Abdalla_Selmi_final_project_CLASS.py`
2. **Frontend GUI (Tkinter)** → Implemented in `Abdalla_Selmi_final_project_GUI.py`

---

## ✨ Features
- **Item Management**: Add, remove, and update grocery items.
- **Cart System**: Maintains cart contents and calculates totals.
- **GUI with Tkinter**: Interactive interface for shopping.
- **Receipt Generation**: Produces unique order IDs for checkout.
- **Object-Oriented Design**: Classes (`Item`, `SmartCart`) encapsulate behavior and data.

---

## 📂 Project Structure
```text
├── Abdalla_Selmi_final_project_CLASS.py   # Backend: OOP classes and business logic
├── Abdalla_Selmi_final_project_GUI.py     # Frontend: Tkinter GUI for user interaction
```

**Key Classes**
- `Item`: Represents a grocery product (name, price, quantity).
- `SmartCart`: Handles adding/removing items, updating quantities, and calculating totals.

---

## 🛠️ Installation & Setup
Requirements:
- Python 3.8+
- Tkinter (bundled with most Python installations)

To run the app:
```bash
# Clone the repository
git clone https://github.com/yourusername/grocery-store-oop.git
cd grocery-store-oop

# Run the GUI program
python Abdalla_Selmi_final_project_GUI.py
```

---

## 🎮 Usage Example
1. Launch the app.
2. Browse available grocery items.
3. Add/remove products from your cart.
4. Click checkout to see:
   - Cart summary
   - Total price
   - Unique receipt/order ID

---

## 📘 Lessons Learned
- Applied **OOP concepts** like encapsulation, constructors, and methods.
- Practiced splitting code into **modular files** (classes vs GUI).
- Built my first **GUI with Tkinter**.
- Learned to connect **frontend actions** with **backend logic**.

---

## 🚀 Roadmap / Future Improvements
- Add persistent data storage (e.g., SQLite or JSON).
- Implement product categories and stock limits.
- Enhance GUI design for a more polished look.
- Support multiple users and saving order history.

---

## 📜 License
This project was created for educational purposes as part of an **OOP course**.  
Feel free to use or adapt it for learning.
