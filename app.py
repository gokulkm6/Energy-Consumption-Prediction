import streamlit as st

st.set_page_config(page_title="Energy Consumption Predictor", page_icon="⚡", layout="centered")

if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = ""
if 'page' not in st.session_state:
    st.session_state.page = "Prediction Form"

USERS = {
    "admin": "admin123",
    "user1": "password1",
    "demo": "demo123"
}

def login():
    st.title("Login to Energy Consumption Predictor")
    st.markdown("Please login to access the Energy Consumption Predictor")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit = st.form_submit_button("🔓 Login", use_container_width=True)
            
            if submit:
                if username in USERS and USERS[username] == password:
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.success(f"Welcome {username}!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
        
        st.markdown("---")
        st.info("**Demo Credentials:**\n\n- Username: `demo` | Password: `demo123`\n\n- Username: `admin` | Password: `admin123`")

def logout():
    st.session_state.authenticated = False
    st.session_state.username = ""
    st.session_state.prediction_result = None
    st.session_state.suggestions_list = []
    st.rerun()

if not st.session_state.authenticated:
    login()
else:
    with st.sidebar:
        st.success(f"👤 Logged in as: **{st.session_state.username}**")
        if st.button("🚪 Logout", use_container_width=True):
            logout()
        
        st.markdown("---")
        st.title("📑 Navigation")
        
        page = st.radio(
            "Go to:",
            ["Prediction Form", "View Results"],
            index=0 if st.session_state.page == "Prediction Form" else 1
        )
        st.session_state.page = page
    
    if page == "Prediction Form":
        import pandas as pd
        import joblib

        try:
            model = joblib.load("best_energy_model.pkl")
        except:
            st.error("❌ Model file 'best_energy_model.pkl' not found. Please ensure it's in the same directory.")
            st.stop()

        if 'prediction_result' not in st.session_state:
            st.session_state.prediction_result = None
        if 'suggestions_list' not in st.session_state:
            st.session_state.suggestions_list = []
        if 'user_name' not in st.session_state:
            st.session_state.user_name = ""
        if 'user_email' not in st.session_state:
            st.session_state.user_email = ""

        st.title("⚡ Energy Consumption Prediction")
        st.markdown("Predict energy usage and get tips to optimize consumption.")

        st.markdown("### 👤 User Information")
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Enter your Name", value=st.session_state.user_name, placeholder="John Doe")
        with col2:
            email = st.text_input("Enter your Email", value=st.session_state.user_email, placeholder="john@example.com")

        st.markdown("---")
        st.markdown("### 🏢 Building Information")

        building_type = st.selectbox("Building Type", ["Residential", "Commercial", "Industrial"])

        col1, col2 = st.columns(2)
        with col1:
            square_footage = st.number_input("🏠 Square Footage", min_value=100, max_value=100000, value=5000, step=100)
            appliances_used = st.number_input("🔌 Appliances Used", min_value=1, max_value=100, value=10, step=1)
            avg_temp = st.number_input("🌡️ Average Temperature (°C)", min_value=-10.0, max_value=50.0, value=25.0, step=0.5)

        with col2:
            num_occupants = st.number_input("👥 Number of Occupants", min_value=1, max_value=300, value=20, step=1)
            day_of_week = st.selectbox("📅 Day of Week", ["Weekday", "Weekend"])

        st.markdown("---")

        if st.button("Predict Energy Consumption", type="primary", use_container_width=True):
            if not name or not email:
                st.error("⚠️ Please enter both name and email before predicting.")
            else:
                with st.spinner("Calculating energy consumption..."):
                    input_df = pd.DataFrame({
                        "Building Type": [building_type],
                        "Square Footage": [square_footage],
                        "Number of Occupants": [num_occupants],
                        "Appliances Used": [appliances_used],
                        "Average Temperature": [avg_temp],
                        "Day of Week": [day_of_week]
                    })
                    
                    pred = model.predict(input_df)[0]
                    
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
                    
                    st.session_state.prediction_result = pred
                    st.session_state.suggestions_list = suggestions
                    st.session_state.user_name = name
                    st.session_state.user_email = email
                    st.session_state.input_data = {
                        "Building Type": building_type,
                        "Square Footage": square_footage,
                        "Number of Occupants": num_occupants,
                        "Appliances Used": appliances_used,
                        "Average Temperature": avg_temp,
                        "Day of Week": day_of_week
                    }
                    
                    st.success("Prediction completed! Redirecting to results page...")
                    st.session_state.page = "View Results"
                    st.rerun()

    elif page == "View Results":
        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart

        st.title("Prediction Results")

        if 'prediction_result' not in st.session_state or st.session_state.prediction_result is None:
            st.warning("⚠️ No prediction available yet. Please go to the 'Prediction Form' page first.")
            if st.button("➡️ Go to Prediction Form"):
                st.session_state.page = "Prediction Form"
                st.rerun()
        else:
            pred = st.session_state.prediction_result
            suggestions = st.session_state.suggestions_list
            name = st.session_state.user_name
            email = st.session_state.user_email
            
            st.markdown("### 👤 User Information")
            col1, col2 = st.columns(2)
            with col1:
                st.info(f"**Name:** {name}")
            with col2:
                st.info(f"**Email:** {email}")
            
            st.markdown("---")
            
            if 'input_data' in st.session_state:
                st.markdown("### 📋 Input Parameters")
                input_data = st.session_state.input_data
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Building Type", input_data["Building Type"])
                    st.metric("Square Footage", f"{input_data['Square Footage']:,} sq ft")
                with col2:
                    st.metric("Number of Occupants", input_data["Number of Occupants"])
                    st.metric("Appliances Used", input_data["Appliances Used"])
                with col3:
                    st.metric("Average Temperature", f"{input_data['Average Temperature']}°C")
                    st.metric("Day of Week", input_data["Day of Week"])
            
            st.markdown("---")
            
            st.markdown("### ⚡ Energy Consumption Prediction")
            
            col1, col2 = st.columns([2, 1])
            with col1:
                st.success(f"# {pred:.2f} KWh")
            with col2:
                if pred < 500:
                    rating = "🟢 Excellent"
                    st.success(f"**Rating:**\n\n{rating}")
                elif pred < 1000:
                    rating = "🟡 Good"
                    st.info(f"**Rating:**\n\n{rating}")
                elif pred < 2000:
                    rating = "🟠 Moderate"
                    st.warning(f"**Rating:**\n\n{rating}")
                else:
                    rating = "🔴 High"
                    st.error(f"**Rating:**\n\n{rating}")
            
            st.markdown("---")
            
            st.markdown("### 💡 Energy Saving Suggestions")
            
            for i, s in enumerate(suggestions, 1):
                st.markdown(f"**{i}.** {s}")
            
            st.markdown("---")
            
            st.markdown("### 📧 Email Results")
            
            col1, col2 = st.columns([2, 1])
            with col1:
                send_email = st.button("📨 Send Results to Email", type="primary", use_container_width=True)
            with col2:
                new_prediction = st.button("🔄 New Prediction", use_container_width=True)
            
            if send_email:
                content = f"Hello {name},\n\n"
                content += f"Your predicted energy consumption is: {pred:.2f} KWh\n\n"
                content += "Here are some energy-saving suggestions for you:\n\n"
                for i, s in enumerate(suggestions, 1):
                    content += f"{i}. {s}\n"
                content += "\n\nBest regards,\nEnergy Consumption Predictor Team"
                
                try:
                    sender_email = "teststreamlit546@gmail.com"
                    sender_password = "osgm qajv qens ffox"

                    message = MIMEMultipart()
                    message["From"] = sender_email
                    message["To"] = email
                    message["Subject"] = "Your Energy Consumption Prediction and Tips"
                    message.attach(MIMEText(content, "plain"))

                    with st.spinner("Sending email..."):
                        server = smtplib.SMTP("smtp.gmail.com", 587)
                        server.starttls()
                        server.login(sender_email, sender_password)
                        server.sendmail(sender_email, email, message.as_string())
                        server.quit()

                    st.success(f"Prediction and suggestions sent to {email} successfully!")

                except Exception as e:
                    st.error(f"❌ Failed to send email: {e}")
            
            if new_prediction:
                st.session_state.prediction_result = None
                st.session_state.suggestions_list = []
                st.session_state.page = "Prediction Form"
                st.rerun()