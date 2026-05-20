import streamlit as st
import pandas as pd
import pickle
import feature_engine

#load model
with open ('./src/model_best_rf.pkl', 'rb') as file_1:
    model_best_rf = pickle.load(file_1)

def run():
    #membuat form
    with st.form(key='student_depression_prediction'):
        id = st.number_input('id siswa',min_value = 1, max_value=1000, value=1, help='id siswa')
        name = st.text_input('nama siswa',value='')
        gender = st.selectbox('gender',('Laki-laki','Perempuan'),index=0)
        age = st.number_input('age', min_value = 3, max_value=50, step=1, help='Usiamu?')
        city = st.text_input('kota',value='--asal mana--')
        profession = st.radio('profesi', ('Student'), index=0)
        academic_pressure = st.slider('academic_pressure', 1, 5, 3)
        work_pressure = st.slider('work_pressure', 1, 5, 3)
        cgpa = st.number_input('rata-rata nilai', min_value=0,max_value=1000, value=0)
        study_satisfaction = st.slider('study_satisfaction', 1, 10, 5)
        job_satisfaction = st.slider('job_satisfaction', 1, 10, 5)
        sleep_duration = st.radio('sleep_duration', ('More than 8 hours', '7-8 Hours','5-6 Hours'), index=0)
        dietary_habits =  st.selectbox('dietary_habits',('Unhealthy','Moderate','Healthy'),index=0)
        degree = st.radio('degree', ('Class 12'), index=0)
        have_you_ever_had_suicidal_thoughts = st.radio('suicide_thoughts?', ('Yes', 'No'), index=0)
        work_study_hours = st.number_input('study_hours', min_value=1,max_value=24, value=1)
        financial_stress = st.slider('financial_stress', 1, 5, 3)
        family_history_of_mental_illness = st.radio('history_mental_illness', ('Yes', 'No'), index=0)

        submitted= st.form_submit_button('Predict')

        #create a new data
        inf_user = {
        
            'id' : id, 
            'Gender':gender,
            'Age':age, 
            'City':city, 
            'Profession':profession, 
            'Academic Pressure':academic_pressure,
            'Work Pressure':work_pressure, 
            'CGPA':cgpa, 
            'Study Satisfaction':study_satisfaction, 
            'Job Satisfaction':job_satisfaction,
            'Sleep Duration':sleep_duration, 
            'Dietary Habits':dietary_habits, 
            'Degree':degree,
            'Have you ever had suicidal thoughts ?': have_you_ever_had_suicidal_thoughts, 
            'Work/Study Hours':work_study_hours,
            'Financial Stress':financial_stress, 
            'Family History of Mental Illness':family_history_of_mental_illness}

    data_inf = pd.DataFrame([inf_user])
    st.dataframe(data_inf)

    if submitted :
        #predict class student
        result_pred = model_best_rf.predict(data_inf)

        st.write('## Rating :', int(result_pred[0]))




if __name__ =='__main__':
    run()

    