from flask import Flask, request

app = Flask(__name__)

# City Best College - Class 11 - Faisalabad
results = {
    "190121": {"name": "Ahmad", "marks": "888 / 1100", "grade": "A+", "status": "PASS"},
    "190922": {"name": "Ali", "marks": "657 / 1100", "grade": "C", "status": "PASS"},
    "190923": {"name": "Ammar", "marks": "896 / 1100", "grade": "A+", "status": "PASS"},
    "190924": {"name": "Faisal", "marks": "701 / 1100", "grade": "B", "status": "PASS"},
    "190925": {"name": "Arman", "marks": "750 / 1100", "grade": "A", "status": "PASS"},
}

@app.route('/', methods=['GET', 'POST'])
def home():
    result_html = ""
    if request.method == 'POST':
        roll = request.form.get('roll').strip()
        if roll in results:
            s = results[roll]
            result_html = f"""
            <div style='background:#e8f5e9; padding:20px; border-radius:12px; text-align:left; max-width:350px; margin:auto; line-height:1.8'>
            <b>College:</b> City Best College, Faisalabad<br>
            <b>Class:</b> 11<br>
            <b>Naam:</b> {s['name']}<br>
            <b>Roll No:</b> {roll}<br>
            <b>Marks:</b> {s['marks']}<br>
            <b>Grade:</b> {s['grade']}<br>
            <b>Status:</b> {s['status']} ✅
            </div>
            """
        else:
            result_html = "<h3>❌ Ye Roll Number nahi mila</h3>"
    
    return f"""
    <div style="text-align:center; font-family:Arial; padding:20px; background:#eef2f7; min-height:100vh">
    <h1 style="color:#0b3d91">CITY BEST COLLEGE FAISALABAD</h1>
    <h2>Class 11 Result 2026</h2>
    <p>City Results For Students</p>
    <form method="POST">
        <input name="roll" placeholder="Roll Number Likhen" style="padding:13px; font-size:18px; border-radius:8px; width:280px; text-align:center">
        <br><br>
        <button style="padding:13px 30px; background:#0b3d91; color:white; border:none; border-radius:8px; font-size:18px">Result Dekhen</button>
    </form>
    <br>{result_html}
    </div>
    """
import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)