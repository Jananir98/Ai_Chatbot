from flask import Flask, render_template, session, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets
from groq import Groq
import os

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# ✅ Groq setup
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class Form(FlaskForm):
    text = StringField('Enter text', validators=[DataRequired()])
    submit = SubmitField('Submit')

@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()

    if 'chat_history' not in session:
        session['chat_history'] = []

    if form.validate_on_submit():
        text = form.text.data

        # Build messages with conversation context for the API
        api_messages = []
        for msg in session['chat_history']:
            api_messages.append({"role": msg["role"], "content": msg["content"]})
        api_messages.append({"role": "user", "content": text})

        response = client.chat.completions.create(
            messages=api_messages,
            model="llama-3.1-8b-instant"
        )

        output = response.choices[0].message.content

        # Save both messages to history
        session['chat_history'].append({"role": "user", "content": text})
        session['chat_history'].append({"role": "assistant", "content": output})
        session.modified = True

        form.text.data = ''

    return render_template('home.html', form=form, chat_history=session['chat_history'])

@app.route('/clear')
def clear():
    session.pop('chat_history', None)
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)