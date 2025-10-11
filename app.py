import streamlit as st
import pandas as pd
import joblib
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

st.set_page_config(page_title="Energy Consumption Predictor", page_icon="⚡", layout="centered")

model = joblib.load("best_energy_model.pkl")

st.title("Energy Consumption Prediction")
name = st.text_input("Enter your Name")
email = st.text_input("Enter your Email")

st.markdown("Predict energy usage and get tips to optimize consumption.")

building_type = st.selectbox("🏢 Building Type", ["Residential", "Commercial", "Industrial"])
square_footage = st.number_input("🏠 Square Footage", 100, 100000, 5000)
num_occupants = st.number_input("👥 Number of Occupants", 1, 300, 20)
appliances_used = st.number_input("🔌 Appliances Used", 1, 100, 10)
avg_temp = st.number_input("🌡️ Average Temperature (°C)", -10.0, 50.0, 25.0)
day_of_week = st.selectbox("📅 Day of Week", ["Weekday", "Weekend"])

if st.button(" Predict Energy Consumption"):
    input_df = pd.DataFrame({
        "Building Type": [building_type],
        "Square Footage": [square_footage],
        "Number of Occupants": [num_occupants],
        "Appliances Used": [appliances_used],
        "Average Temperature": [avg_temp],
        "Day of Week": [day_of_week]
    })
    pred = model.predict(input_df)[0]
    st.success(f"⚡ Predicted Energy Consumption: **{pred:.2f} KWh**")

    suggestions = []
    if appliances_used > 10:
        suggestions.append("Reduce the number of appliances or switch to energy-efficient models.")
    if num_occupants > 30 and building_type != "Residential":
        suggestions.append("Optimize occupancy to reduce unnecessary energy usage.")
    if avg_temp > 25:
        suggestions.append("Use efficient cooling systems and improve insulation.")
    if day_of_week == "Weekday" and building_type == "Commercial":
        suggestions.append("Consider flexible work schedules or remote working to save energy.")
    if square_footage > 20000:
        suggestions.append("Close or zone off unused spaces to save heating and cooling energy.")
    if building_type == "Industrial":
        suggestions.append("Schedule heavy machinery usage during off-peak hours.")
    if avg_temp < 18:
        suggestions.append("Optimize heating systems and improve insulation to reduce heating costs.")
    if building_type == "Residential" and num_occupants > 5:
        suggestions.append("Encourage energy-saving habits among occupants, such as turning off lights/appliances when not in use.")
    if appliances_used > 25:
        suggestions.append("Regularly maintain appliances to ensure energy efficiency.")
    if day_of_week == "Weekend" and building_type == "Commercial":
        suggestions.append("Reduce or shut down non-essential equipment during weekends to save energy.")
    if square_footage < 5000 and building_type == "Commercial":
        suggestions.append("Use energy-efficient lighting such as LEDs in smaller spaces to minimize energy use.")
    if building_type == "Industrial" and appliances_used > 30:
        suggestions.append("Implement energy management systems to monitor and control industrial equipment usage.")
    if avg_temp > 30 and building_type == "Residential":
        suggestions.append("Use ceiling fans and natural ventilation to reduce reliance on air conditioning.")
    if num_occupants < 10 and building_type == "Commercial":
        suggestions.append("Consider consolidating operations to reduce space heating/cooling needs.")
    
    if len(suggestions) == 0:
        suggestions.append("Your energy consumption seems optimized based on the given inputs!")

    if suggestions:
        st.markdown("### Energy Saving Suggestions:")
        for s in suggestions:
            st.write("- " + s)
    else:
        st.write("Your energy consumption seems optimized based on the given inputs!")

    content = f"Hello {name},\n\n"
    content += f"Your predicted energy consumption is: {pred:.2f} KWh\n\n"
    content += "Here are some energy-saving suggestions for you:\n"
    for s in suggestions:
        content += f"- {s}\n"
    content += "\nBest regards,\nEnergy Consumption Predictor Team"
    
    if not name or not email:
        st.error("Please enter both name and email.")
    else:
        try:
            sender_email = "teststreamlit546@gmail.com"
            sender_password = "osgm qajv qens ffox"

            message = MIMEMultipart()
            message["From"] = sender_email
            message["To"] = email
            message["Subject"] = "Your Energy Consumption Prediction and Tips"
            message.attach(MIMEText(content, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, email, message.as_string())
            server.quit()

            st.success(f"Prediction and suggestions sent to {email} successfully!")

        except Exception as e:
            st.error(f"Failed to send email: {e}")