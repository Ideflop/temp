from flask import Flask, request

app = Flask(__name__)

# Define the daily menu
daily_menu = {
    'monday': 'burger',
    'tuesday': 'pizza',
    'wednesday': 'salad',
    'thursday': 'burger',
    'friday': 'pizza',
    'saturday': 'salad',
    'sunday': 'pasta'
}

# Variables to store the day and burger ratings
requested_days = []
burger_ratings = []

@app.route('/menu/<day>', methods=['GET'])
def get_menu(day):
    # Convert the day to lowercase to match the keys in daily_menu
    day = day.lower()
    requested_days.append(day)
    # Get the dish for the given day
    dish = daily_menu.get(day, 'Invalid day')
    print(f"the day: {day}")
    return dish

@app.route('/rating/<dish>/<int:rate>', methods=['GET'])
def rate_dish(dish, rate):
    # Store the rating for the dish
    if dish.lower() == 'burger':
        burger_ratings.append(rate)
    # For demonstration, return a simple message
    return f"Rated {dish} with {rate}"

def get_requested_days():
    return requested_days

def get_burger_ratings():
    return burger_ratings

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)

