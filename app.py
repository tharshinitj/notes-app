from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Create Database Table
def init_db():

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            content TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Home Page
@app.route('/')
def home():

    return render_template('index.html')

# Add Note
@app.route('/add_note', methods=['POST'])
def add_note():

    data = request.json

    content = data['content']

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        'INSERT INTO notes (content) VALUES (?)',
        (content,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        'message': 'Note added successfully'
    })

# Get Notes
@app.route('/get_notes')
def get_notes():

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        'SELECT * FROM notes'
    )

    notes = cursor.fetchall()

    conn.close()

    notes_list = []

    for note in notes:

        notes_list.append({

            'id': note[0],

            'content': note[1],

            'created_at': note[2]
        })

    return jsonify(notes_list)

# Delete Note
@app.route('/delete_note/<int:id>', methods=['DELETE'])
def delete_note(id):

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        'DELETE FROM notes WHERE id=?',
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        'message': 'Note deleted'
    })

# Edit Note
@app.route('/edit_note/<int:id>', methods=['PUT'])
def edit_note(id):

    data = request.json

    content = data['content']

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute(
        'UPDATE notes SET content=? WHERE id=?',
        (content, id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        'message': 'Note updated'
    })

if __name__ == '__main__':

    app.run(debug=True)