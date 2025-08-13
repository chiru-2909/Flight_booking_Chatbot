# Airline Chatbot Pro

![Airline Chatbot](https://img.shields.io/badge/Airline-Chatbot-blue)
![Python](https://img.shields.io/badge/Python-3.11-green)
![Flask](https://img.shields.io/badge/Flask-Web-green)

**Airline Chatbot Pro** is an advanced, interactive web-based chatbot application designed to enhance airline customer service. Built with Python and web technologies, this project allows users to check flights, book tickets, check PNR status, and get real-time flight details in a user-friendly interface.

---

## Features

* ✈️ **Flight Booking**: Search for available flights, select preferred seats, and book tickets.
* 📄 **PNR Status Checking**: Check ticket confirmation and travel details using PNR number.
* 🕒 **Flight Details**: View flight timings, source, destination, and airline information.
* 🤖 **Interactive Chatbot**: AI-powered assistant to guide users through bookings and inquiries.
* 📱 **Responsive UI/UX**: Modern, mobile-friendly interface.
* 🏢 **Official Airline Descriptions**: Displays authentic airline information after each booking.
* 🌐 **Favicon and Branding**: Customized airline icon for browser tab.

---

## Tech Stack

* **Backend**: Python (Flask)
* **Frontend**: HTML, CSS, JavaScript
* **Data Handling**: JSON or CSV files for flight data
* **Styling**: Responsive custom CSS
* **Browser Support**: Chrome, Edge, Firefox, Mobile Browsers

---

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/airline-chatbot-pro.git
   ```
2. Navigate to the project folder:

   ```bash
   cd airline-chatbot-pro
   ```
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
5. Run the Flask server:

   ```bash
   python app.py
   ```
6. Open your browser at:

   ```
   http://127.0.0.1:5000
   ```

---

## Project Structure

```
airline-chatbot-pro/
│
├─ static/
│   ├─ css/       # Stylesheets
│   ├─ js/        # Frontend scripts
│   └─ images/    # Airline icons and images
│
├─ templates/
│   ├─ index.html     # Landing page
│   ├─ chat.html      # Chat interface
│   └─ booking.html   # Flight booking page
│
├─ app.py             # Flask backend
├─ flights.json       # Flight data storage
├─ requirements.txt
└─ README.md
```

---

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

---

## Future Enhancements

* Integration with live airline APIs for real-time booking.
* Multi-language support.
* Advanced AI-powered chatbot with NLP capabilities.
