import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pipeline.model_training import ModelTrainer
from pipeline.evaluation import Evaluation
from pipeline.prediction import Predictor
from pipeline.preprocessing import Preprocessing
from auth.auth_manager import AuthManager
from lime.lime_tabular import LimeTabularExplainer
from pipeline.recommendation import RecommendationEngine

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Root Cause Analysis", layout="wide")
auth = AuthManager()
# ---------------- LOAD CSS ----------------
def load_css(file_name):
    with open(f"ui/{file_name}") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)



# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "Login"


# ================= LOGIN PAGE =================
if st.session_state.page == "login":
    load_css("login.css")

    import base64

    def get_base64(img_path):
        with open(img_path, "rb") as f:
            return base64.b64encode(f.read()).decode()

    img = get_base64("background.png")

    st.markdown(f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background: linear-gradient(rgba(255,255,255,0.3), rgba(255,255,255,0.3)),
                    url("data:image/png;base64,{img}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    </style>
    """, unsafe_allow_html=True)
    st.markdown(" ", unsafe_allow_html=True)
    left, center, right = st.columns([1,2,1])

    with center:


        # -------- FORM --------
        with st.form("auth_form"):

            st.markdown("<h2 style='text-align:center;'>Root Cause Analysis System</h2>", unsafe_allow_html=True)

            if st.session_state.auth_mode == "Login":

                st.subheader("Authentication")
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")

                submit = st.form_submit_button("Login")
                st.markdown("New user? *Go to Register*")
            else:

                st.subheader("Create Account")
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                confirm = st.text_input("Confirm Password", type="password")

                submit = st.form_submit_button("Register")
                st.markdown("Already have an account? *Go to Login*")
     # 🚨 STOP EXECUTION
        # -------- RADIO BELOW FORM (CENTERED) --------
        col1, col2, col3 = st.columns([1,2,1])
        with col2:
            choice = st.radio(
                "",
                ["Login", "Register"],
                index=0 if st.session_state.auth_mode == "Login" else 1,
                horizontal=True
            )
            if choice != st.session_state.auth_mode:
                st.session_state.auth_mode = choice
                st.rerun()

        # -------- HANDLE ACTION --------
        if submit:

            if st.session_state.auth_mode == "Login":

                # 🔥 replace with your auth logic
                success, msg = auth.login(username, password)

                if success:
                    st.session_state.page = "dashboard"
                    st.rerun()
                else:
                    st.error(msg)
            
            else:
                if password != confirm:
                    st.error("Passwords do not match")
                else:
                    st.success("Registered successfully")
            
    st.stop() 

# ---------------- LOGIN / REGISTER ----------------
# ---------------- LOGIN PAGE ----------------


# ---------------- MAIN APP ----------------
if st.session_state.page == "dashboard":
    load_css("dashboard.css")
    st.markdown("<h2 style='text-align:center;'>Root Cause Analysis System</h1>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align:center;'>AI Powered Failure Detection</h4>", unsafe_allow_html=True)

    st.sidebar.title("MENU")
    page = st.sidebar.radio("Go to", ["Home","Upload Dataset","Train Model","Prediction","Recommendations"])

if st.sidebar.button("Logout"):
    st.session_state.page ="login"
    st.rerun()

# ---------------- HOME ----------------
if page == "Home":

    st.markdown("## 📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    data_status = "Uploaded ✅" if "data" in st.session_state else "Not Uploaded ❌"
    model_status = "Trained ✅" if "models" in st.session_state else "Not Trained ❌"

    if "accuracies" in st.session_state:
        acc = round(max(st.session_state["accuracies"].values())*100,2)
        acc_text = f"{acc}%"
    else:
        acc_text = "--"

    with col1:
        st.markdown(f'<div class="card">📁 Dataset<br><b>{data_status}</b></div>', unsafe_allow_html=True)

    with col2:
        st.markdown(f'<div class="card">🤖 Model<br><b>{model_status}</b></div>', unsafe_allow_html=True)

    with col3:
        st.markdown(f'<div class="card">📈 Accuracy<br><b>{acc_text}</b></div>', unsafe_allow_html=True)

# ---------------- UPLOAD ----------------
elif page == "Upload Dataset":

    file = st.file_uploader("Upload CSV File")

    if file:
        df = pd.read_csv(file)
        st.session_state["data"] = df
        st.dataframe(df.head())

# ---------------- TRAIN ----------------
elif page == "Train Model":

    if "data" not in st.session_state:
        st.warning("Upload dataset first")

    else:
        df = st.session_state["data"]

        prep = Preprocessing()
        X_train, X_test, y_train, y_test = prep.process(df)

        trainer = ModelTrainer()
        models = trainer.train(X_train, y_train)

        evaluator = Evaluation()
        accuracies = evaluator.evaluate(models, X_test, y_test)

        st.session_state["models"] = models
        st.session_state["accuracies"] = accuracies
        st.session_state["prep"] = prep
        st.session_state["X_train"] = X_train

        st.success("Models trained successfully!")

        # 🔥 DISPLAY METRICS
        st.markdown("##  Model Performance Comparison")

        for name, metrics in accuracies.items():

            st.markdown(f"""
    <div style="
    background: #ffffff;
    padding: 6px 10px;   
    border-radius: 8px;
    margin: 6px auto;    
    width: 50%;          
    text-align: center;
    box-shadow: 0px 2px 5px rgba(0,0,0,0.1);
">
    <h5 style="margin:0;">🔹 {name.upper()}</h5>
</div>
    """, unsafe_allow_html=True)
   
            col1, col2, col3, col4 = st.columns([1,1,1,1])

            col1.metric("Accuracy", f"{metrics['accuracy']*100:.2f}%")
            col2.metric("Precision", f"{metrics['precision']*100:.2f}%")
            col3.metric("Recall", f"{metrics['recall']*100:.2f}%")
            col4.metric("F1 Score", f"{metrics['f1']*100:.2f}%")

        df_metrics = pd.DataFrame(accuracies).T
        st.markdown("##  Metrics Table")
        st.dataframe(df_metrics.style.format("{:.2%}"))
         # 🔥 BEST MODEL FIXED
        best_model_name = max(
            accuracies,
            key=lambda x: accuracies[x]['accuracy']
        )

        st.markdown(f"##  Best Model: {best_model_name}")

        model_obj = models[best_model_name]
        model = model_obj.model

        if hasattr(model, "feature_importances_"):

            st.subheader("Feature Importance")

            plt.figure()
            plt.barh(prep.columns, model.feature_importances_)
            plt.title("Feature Importance")

            st.pyplot(plt)
       
# ---------------- PREDICTION ----------------
elif page == "Prediction": 
    prep = st.session_state["prep"]  

    if "models" not in st.session_state:  
        st.warning("Train model first")  

    else:  
        models = st.session_state["models"]  
        accuracies = st.session_state["accuracies"]  
        prep = st.session_state["prep"]  
        X_train = st.session_state["X_train"]

       
        filtered = {k: v for k, v in accuracies.items() if k != "decision_tree"}  
        best_model_name = max(
            accuracies,
            key=lambda x: accuracies[x]['accuracy']
        )

        model_obj = models[best_model_name]  
        model = model_obj.model   

        st.write(f"### Using Model: {best_model_name}")  

        input_data = []

        for col in prep.columns:

            if col == "service_name":
                options = list(prep.service_le.classes_)
                selected = st.selectbox("service_name", options)
                val = prep.service_le.transform([selected])[0]

            else:
                val = st.number_input(col, value=0.0)

            input_data.append(val) 

        if st.button("Predict"):  

            predictor = Predictor()  

            result = predictor.predict(  
                model_obj,  
                input_data,  
                prep.columns,  
                prep.le  
            )  

            st.success(f" Predicted Root Cause: {result}")  
            
            # ---------------- LIME ----------------
            st.subheader("LIME Explanation")

            input_df = pd.DataFrame([input_data], columns=prep.columns)

            
            input_df = input_df.reindex(columns=X_train.columns, fill_value=0)

            X_sample = X_train.sample(min(1000, len(X_train)))

            explainer = LimeTabularExplainer(
                training_data=X_sample.values,
                feature_names=X_train.columns.tolist(),
                mode='classification'
            )

            exp = explainer.explain_instance(
                input_df.iloc[0].values,
                model.predict_proba,
                num_features=5
            )

           
            st.pyplot(exp.as_pyplot_figure())

            # TEXT EXPLANATION
            st.subheader(" Explanation")

            explanation_list = exp.as_list()

            explanation = f"The model predicts **{result}**.\n\nMain factors:\n"

            for feature, value in explanation_list[:3]:
                explanation += f"- {feature} (impact: {value:.4f})\n"
            explanation += "\nThese abnormmal system metrics strongly contributed to the failure prediction."

            st.info(explanation)

#------------------------------------recomendations-------------------------------
elif page == "Recommendations":

    if "models" not in st.session_state:
        st.warning("Train model first")

    else:
        prep = st.session_state["prep"]

        st.subheader("Enter Input Values")

        input_data = []

        for col in prep.columns:

            if col == "service_name":
                options = list(prep.service_le.classes_)
                selected = st.selectbox("service_name", options)
                val = prep.service_le.transform([selected])[0]
            else:
                val = st.number_input(col, value=0.0)

            input_data.append(val)

        if st.button("Get Recommendations"):

            input_df = pd.DataFrame([input_data], columns=prep.columns)

            # 👉 Prediction
            models = st.session_state["models"]
            accuracies = st.session_state["accuracies"]

            best_model_name = max(
            accuracies,
            key=lambda x: accuracies[x]['accuracy']
        )
            model_obj = models[best_model_name]

            predictor = Predictor()

            result = predictor.predict(
                model_obj,
                input_data,
                prep.columns,
                prep.le
            )

            st.success(f"Predicted Service: {result}")

            # 👉 Recommendations
            rec_engine = RecommendationEngine()
            recs = rec_engine.get_recommendations(result, input_df)

            st.subheader("Smart Recommendations")

            # -------- GROUP BY SEVERITY --------
            high = [r for s, r in recs if s == "High"]
            medium = [r for s, r in recs if s == "Medium"]
            low = [r for s, r in recs if s == "Low"]

            # 🔴 HIGH
            if high:
                st.markdown("### High Priority Issues")
                for r in high:
                    st.markdown(f"""
        <div style="
            background-color:#fdecea;
            border-left:6px solid #dc3545;
            padding:10px;
            border-radius:8px;
            color:#842029;
            margin-bottom:10px;">
        • 🔴 {r}
        </div>
        """, unsafe_allow_html=True)


            # 🟠 MEDIUM
            if medium:
                st.markdown("### Medium Priority Issues")
                for r in medium:
                    st.markdown(f"""
        <div style="
            background-color:#fff3cd;
            border-left:6px solid #ffc107;
            padding:10px;
            border-radius:8px;
            color:#664d03;
            margin-bottom:10px;">
        • 🟠 {r}
        </div>
        """, unsafe_allow_html=True)
            # 🟢 LOW
            if low:
                st.markdown("### Low Priority / Suggestions")
                for r in low:
                    st.markdown(f"""
        <div style="
            background-color:#e6f4ea;
            border-left:6px solid #28a745;
            padding:10px;
            border-radius:8px;
            color:#155724;
            margin-bottom:10px;">
        • 🟢 {r}
        </div>
        """, unsafe_allow_html=True)
            
