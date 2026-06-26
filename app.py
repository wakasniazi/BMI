import gradio as gr

def calculate_bmi(height, weight):

    if height <= 0 or weight <= 0:
        return (
            "❌ Please enter valid values.",
            "",
            "",
            ""
        )

    height_m = height / 100
    bmi = weight / (height_m ** 2)
    bmi = round(bmi, 2)

    # BMI Category
    if bmi < 18.5:
        category = "🔵 Underweight"
        advice = (
            "You are below the recommended weight range. "
            "Consider a balanced diet and consult a healthcare professional if needed."
        )

    elif bmi < 25:
        category = "🟢 Normal Weight"
        advice = (
            "Excellent! Your BMI falls within the healthy range. "
            "Maintain your healthy lifestyle."
        )

    elif bmi < 30:
        category = "🟠 Overweight"
        advice = (
            "You are above the healthy weight range. "
            "Regular exercise and a balanced diet are recommended."
        )

    else:
        category = "🔴 Obese"
        advice = (
            "Your BMI indicates obesity. "
            "Consider consulting a healthcare professional for personalized advice."
        )

    # Healthy weight range
    min_weight = round(18.5 * (height_m ** 2), 1)
    max_weight = round(24.9 * (height_m ** 2), 1)

    healthy_range = f"{min_weight} kg - {max_weight} kg"

    return bmi, category, healthy_range, advice


with gr.Blocks(title="BMI Calculator") as demo:

    gr.Markdown(
        """
# 🏥 BMI Calculator

Calculate your **Body Mass Index (BMI)** using your height and weight.

BMI Categories:

- 🔵 Underweight: Below 18.5
- 🟢 Normal: 18.5 – 24.9
- 🟠 Overweight: 25 – 29.9
- 🔴 Obese: 30 and above
"""
    )

    with gr.Row():

        height = gr.Number(
            label="Height (cm)",
            value=170
        )

        weight = gr.Number(
            label="Weight (kg)",
            value=70
        )

    calculate_btn = gr.Button("Calculate BMI")

    bmi = gr.Number(label="BMI")

    category = gr.Textbox(label="BMI Category")

    healthy = gr.Textbox(label="Healthy Weight Range")

    advice = gr.Textbox(
        label="Health Advice",
        lines=4
    )

    calculate_btn.click(
        calculate_bmi,
        inputs=[height, weight],
        outputs=[bmi, category, healthy, advice]
    )

    gr.Markdown(
        """
---
### 📖 BMI Formula

**BMI = Weight (kg) ÷ Height² (m²)**

**Example**

Height = 170 cm

Weight = 70 kg

BMI = 70 ÷ (1.70 × 1.70) = **24.22**
"""
    )

demo.launch()