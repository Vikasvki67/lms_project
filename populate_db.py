"""
Script to populate the database with sample course data.
Run with: python manage.py shell < populate_db.py
"""
from courses.models import Course

# Sample engineering courses
courses_data = [
    {
        'code': 'CSE301',
        'name': 'Data Structures and Algorithms',
        'description': 'Learn fundamental data structures like arrays, linked lists, stacks, queues, and trees. Master algorithm design, complexity analysis, and optimization techniques.',
        'department': 'CSE',
        'credits': 4,
        'instructor': 'Dr. Rajesh Kumar',
        'capacity': 60,
    },
    {
        'code': 'CSE302',
        'name': 'Database Management Systems',
        'description': 'Study relational databases, SQL, normalization, and database design. Understand transaction management and query optimization.',
        'department': 'CSE',
        'credits': 4,
        'instructor': 'Prof. Priya Singh',
        'capacity': 55,
    },
    {
        'code': 'CSE303',
        'name': 'Web Development',
        'description': 'Learn full-stack web development including HTML, CSS, JavaScript, and backend frameworks. Build responsive and scalable web applications.',
        'department': 'CSE',
        'credits': 3,
        'instructor': 'Dr. Amit Patel',
        'capacity': 50,
    },
    {
        'code': 'ECE301',
        'name': 'Digital Signal Processing',
        'description': 'Introduction to signal processing theory, Fourier analysis, filtering, and applications in communication systems.',
        'department': 'ECE',
        'credits': 4,
        'instructor': 'Prof. Vikram Sharma',
        'capacity': 45,
    },
    {
        'code': 'ECE302',
        'name': 'Microcontroller Design',
        'description': 'Design and implementation of microcontroller-based systems. Programming and interfacing with sensors and actuators.',
        'department': 'ECE',
        'credits': 4,
        'instructor': 'Dr. Suresh Verma',
        'capacity': 40,
    },
    {
        'code': 'ME301',
        'name': 'Thermodynamics',
        'description': 'Study of heat, temperature, and energy. Laws of thermodynamics and their applications in engineering systems.',
        'department': 'ME',
        'credits': 4,
        'instructor': 'Prof. Anil Gupta',
        'capacity': 50,
    },
    {
        'code': 'ME302',
        'name': 'Manufacturing Processes',
        'description': 'Comprehensive study of various manufacturing techniques, machining, forming, and casting processes.',
        'department': 'ME',
        'credits': 3,
        'instructor': 'Dr. Mohit Jain',
        'capacity': 48,
    },
    {
        'code': 'CE301',
        'name': 'Structural Analysis',
        'description': 'Analysis of statically determinate and indeterminate structures. Methods of joints, sections, and moment distribution.',
        'department': 'CE',
        'credits': 4,
        'instructor': 'Prof. Rahul Nair',
        'capacity': 52,
    },
    {
        'code': 'CE302',
        'name': 'Concrete Technology',
        'description': 'Study of cement, aggregates, concrete mix design, strength testing, and durability of concrete structures.',
        'department': 'CE',
        'credits': 3,
        'instructor': 'Dr. Neha Desai',
        'capacity': 50,
    },
    {
        'code': 'EE301',
        'name': 'Power Systems',
        'description': 'Generation, transmission, distribution of electrical power. Load flow analysis and power system protection.',
        'department': 'EE',
        'credits': 4,
        'instructor': 'Prof. Rajendra Singh',
        'capacity': 55,
    },
    {
        'code': 'EE302',
        'name': 'Electric Machines',
        'description': 'Study of DC machines, transformers, and AC machines. Principles of operation and performance characteristics.',
        'department': 'EE',
        'credits': 4,
        'instructor': 'Dr. Arjun Reddy',
        'capacity': 50,
    },
]

print("Creating sample courses...")
for course_data in courses_data:
    course, created = Course.objects.get_or_create(
        code=course_data['code'],
        defaults=course_data
    )
    if created:
        print(f"Created: {course.code} - {course.name}")
    else:
        print(f"Already exists: {course.code}")

print("\nDatabase population complete!")
