# import google.generativeai as genai

# genai.configure(api_key="AIzaSyDDMRY73oXt1sQj1cFMSOknF9_0FbqOpWM")

# def get_motivation_feedback(name, career, skills):
#     prompt = f"""
#     The student {name} has shown these skill levels:
#     {skills}

#     Based on their strengths and interest, we predict the most suitable career is: {career}.
#     Provide a short, encouraging motivational message for the student to pursue this career.
#     """

#     try:
#         model = genai.GenerativeModel(model_name="gemini-2.0-flash")
#         response = model.generate_content(prompt)
#         return response.text if response.text else "You're on the right track! Keep learning and growing."
#     except Exception as e: 
#         print("Gemini API Error:", e)
#         return "You're on the right track! Keep learning and growing."


import google.generativeai as genai

# Step 1: Configure your API key
genai.configure(api_key="AIzaSyDDMRY73oXt1sQj1cFMSOknF9_0FbqOpWM")  # Replace with your actual key securely in prod

def get_motivation_feedback(name, career, skills):
    """
    Generates a motivational message using Gemini based on a student's name, career recommendation, and skills.
    
    Parameters:
    - name (str): Name of the student
    - career (str): Recommended career path
    - skills (dict or str): Skills data (stringified or listed)

    Returns:
    - str: Motivational message
    """
    
    prompt = f"""
    The student {name} has shown these skill levels:
    {skills}

    Based on their strengths and interest, we predict the most suitable career is: {career}.
    Provide a short, encouraging motivational message for the student to pursue this career.
    """

    try:
        model = genai.GenerativeModel(model_name="gemini-1.5-flash")  # Updated model name if "gemini-2.0-flash" fails
        response = model.generate_content(prompt)
        return response.text.strip() if response.text else "You're on the right track! Keep learning and growing."
    except Exception as e: 
        print("Gemini API Error:", e)
        return "You're on the right track! Keep learning and growing."
