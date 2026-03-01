from app import create_app, db

app = create_app()

@app.cli.command('init-db')
def init_db():
    """Create all tables."""
    db.create_all()
    print('Database tables created.')

@app.cli.command('seed')
def seed():
    """Add sample data."""
    from app import bcrypt
    from app.models import User, Task, TestCase, TypingText
    
    # Teacher account
    if not User.query.filter_by(username='teacher').first():
        teacher = User(
            username='teacher',
            email='teacher@example.com',
            password_hash=bcrypt.generate_password_hash('teacher123').decode('utf-8'),
            role='teacher'
        )
        db.session.add(teacher)
        db.session.flush()
        
        # Sample tasks
        tasks_data = [
            {
                'title': 'Сумма двух чисел',
                'description': 'Напишите программу, которая считывает два числа и выводит их сумму.',
                'difficulty': 'easy',
                'task_type': 'regular',
                'starter_code': 'a = int(input())\nb = int(input())\n# ваш код здесь',
                'tests': [('1\n2', '3', True), ('10\n20', '30', True), ('-5\n3', '-2', False)]
            },
            {
                'title': 'Чётное или нечётное',
                'description': 'Введите число. Выведите "even" если чётное, "odd" если нечётное.',
                'difficulty': 'easy',
                'task_type': 'regular',
                'starter_code': 'n = int(input())\n',
                'tests': [('4', 'even', True), ('7', 'odd', True), ('0', 'even', False)]
            },
            {
                'title': 'FizzBuzz',
                'description': 'Для чисел от 1 до N:\n- если кратно 3 — выведи "Fizz"\n- если кратно 5 — выведи "Buzz"\n- если кратно 15 — выведи "FizzBuzz"\n- иначе выведи число',
                'difficulty': 'medium',
                'task_type': 'regular',
                'starter_code': 'n = int(input())\nfor i in range(1, n + 1):\n    pass  # ваш код',
                'tests': [('5', '1\n2\nFizz\n4\nBuzz', True), ('15', '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz', True)]
            },
            {
                'title': 'Быстрое сложение',
                'description': 'Введите два числа через пробел. Выведи их сумму.\n(Задача на скорость!)',
                'difficulty': 'easy',
                'task_type': 'speed',
                'starter_code': '',
                'tests': [('3 7', '10', True), ('100 200', '300', True)]
            },
        ]
        
        for td in tasks_data:
            task = Task(
                title=td['title'],
                description=td['description'],
                difficulty=td['difficulty'],
                task_type=td['task_type'],
                starter_code=td['starter_code'],
                created_by=teacher.id
            )
            db.session.add(task)
            db.session.flush()
            for inp, out, is_sample in td['tests']:
                tc = TestCase(task_id=task.id, input_data=inp, 
                              expected_output=out, is_sample=is_sample, points=10)
                db.session.add(tc)
        
        # Typing texts
        typing_texts = [
            ('Программирование на Python', 
             'Python — это высокоуровневый язык программирования с ясным синтаксисом. Он отлично подходит для начинающих и профессионалов. Код на Python читается почти как обычный английский текст.',
             'general', 'easy'),
            ('Основы алгоритмов',
             'Алгоритм — это последовательность шагов для решения задачи. Хороший алгоритм должен быть понятным, эффективным и корректным. Изучение алгоритмов помогает мыслить структурированно.',
             'general', 'easy'),
            ('Пример кода',
             'def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\nresult = factorial(5)\nprint(result)',
             'code', 'medium'),
        ]
        
        for title, content, cat, diff in typing_texts:
            t = TypingText(title=title, content=content, category=cat, difficulty=diff)
            db.session.add(t)
        
        db.session.commit()
        print('Seed data added! Teacher: teacher / teacher123')
    else:
        print('Data already exists.')


if __name__ == '__main__':
    app.run(debug=True)
