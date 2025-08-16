
# Flask Portfolio

A clean personal portfolio website built with **Flask**, **Jinja2**, and simple **HTML/CSS**.

## Features
- Home page with hero section and quick intro
- Projects page rendering a list via Jinja2
- Contact form (stores messages to `instance/contact_messages.csv`)
- Responsive layout with basic CSS
- Clear folder structure and `requirements.txt`

## Folder Structure
```text
flask-portfolio/
├─ app.py
├─ requirements.txt
├─ README.md
├─ templates/
│  ├─ base.html
│  ├─ index.html
│  ├─ projects.html
│  ├─ contact.html
│  └─ 404.html
└─ static/
   ├─ css/style.css
   ├─ js/main.js
   └─ images/
```

## Run Locally
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate

pip install -r requirements.txt
python app.py
```
App will run at: http://127.0.0.1:5000

## How the Contact Form Works
- Method: **POST** to `/contact`
- Flask reads `name`, `email`, `message`
- Basic validation
- Stores each submission in `instance/contact_messages.csv`

## Interview Q&A (Quick Notes)
1. **What is a template in Flask?**  
   An HTML file containing placeholders/blocks rendered by Jinja2.

2. **What’s Jinja2?**  
   The templating engine used by Flask to embed Python-like expressions into HTML.

3. **How do you pass data to a template?**  
   Use `render_template('file.html', key=value)` and access via `{{ key }}` in the template.

4. **How are forms handled in Flask?**  
   Create route with `methods=['GET','POST']`, read `request.form`, validate, then process/store.

5. **What is `render_template()`?**  
   Renders an HTML template with context variables and returns an HTTP response.

6. **How to style your app?**  
   Put CSS in `static/` and link in templates. You may also use frameworks like Bootstrap.

7. **POST vs GET?**  
   GET retrieves data (parameters in URL), POST sends data in the request body for create/update actions.

8. **What are static files?**  
   Files like CSS/JS/images served from the `static/` folder.

9. **How is routing done in Flask?**  
   Decorate functions with `@app.route('/path')` to map URLs to view functions.

10. **Can Flask serve HTML/CSS/JS?**  
    Yes. HTML via templates, CSS/JS via the `static/` directory.

## Deploy Ideas (Optional)
- **Render**, **Railway**, or **PythonAnywhere** for quick free hosting.

## License
MIT
