import numpy as np
from datetime import datetime

# Initialize the tally dictionary
tally = {
    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'mandarin': [],
    'personal tally': [],
    'project': [],
    'self_love': [],
    'sleep': [],
    'kundalini': [],
    'communicating': [],
    'rest': [],
    'work': [],
    'social': [],
    'tally_count': [],
    'presence': [],
    'cooking': []
}

tally_log=[]

def add_marks(category,marks):
    if category not in tally:
        print(f"Invalid category: {category}")
        return
    tally[category].append(marks)
    tally_log.append({
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'category': category,
        'marks': marks
    })

    print(f"Added {marks} to {category}. Current total:{sum(tally[category])}")

def show_summary():
    print("\n--- Tally Summary ---")
    total =0
    for cat, values in tally.items():
        if cat != 'date':
            cat_sum = sum(values) if values else 0
            print(f"{cat}: {cat_sum}")
            total += cat_sum
    print(f"Overall Total: {total}")

add_marks('mandarin',1.1)
add_marks('personal tally',2)
add_marks('project',3)
add_marks('self_love',.1)
add_marks('sleep',7)
add_marks('rest',1)
add_marks('communicating',1)
add_marks('work',3)
add_marks('social',1)
add_marks('presence',.1)
add_marks('cooking',1)

show_summary()
print("\nLog:",tally_log)