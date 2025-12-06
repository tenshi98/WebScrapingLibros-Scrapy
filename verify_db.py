import sqlite3

# Connect to database
conn = sqlite3.connect('books.db')
cursor = conn.cursor()

# Get total count
cursor.execute('SELECT COUNT(*) FROM libros')
total = cursor.fetchone()[0]
print(f'Total books in database: {total}')

# Get sample books
cursor.execute('SELECT titulo, precio, rating, categoria FROM libros LIMIT 5')
print('\nFirst 5 books:')
for row in cursor.fetchall():
    print(f'  - {row[0]} | ${row[1]} | Rating: {row[2]} | {row[3]}')

# Get statistics by category
cursor.execute('SELECT categoria, COUNT(*) as total FROM libros GROUP BY categoria ORDER BY total DESC LIMIT 5')
print('\nTop 5 categories:')
for row in cursor.fetchall():
    print(f'  - {row[0]}: {row[1]} books')

conn.close()
