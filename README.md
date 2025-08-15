# 🏃 Health & Fitness Tracker with Gamification

A comprehensive Python application for tracking health and fitness activities with gamification elements to keep users motivated and engaged.

## 🎯 Overview

This project provides a complete health and fitness tracking system that combines traditional fitness monitoring with gamification features. Users can log their activities, track progress, earn points, unlock achievements, and level up as they work towards their fitness goals.

## ✨ Key Features

### 📊 Core Tracking Features
- **User Profile Management**: Create and manage personal profiles with BMI and BMR calculations
- **Activity Logging**: Record various fitness activities (running, cycling, swimming, gym workouts, etc.)
- **Health Metrics**: Track calories burned, steps taken, duration, and intensity
- **Progress Monitoring**: View detailed statistics and progress over time
- **Data Persistence**: Automatic saving to JSON file for easy data management

### 🎮 Gamification Elements
- **Points System**: Earn points based on activity duration and intensity
- **Level Progression**: Advance through levels as you accumulate points
- **Achievement System**: Unlock 8 different achievements for reaching milestones
- **Challenges**: Built-in challenges to maintain motivation
- **Progress Visualization**: Clear display of your fitness journey

## 🏆 Achievement System

| Achievement | Description | Requirement |
|-------------|-------------|-------------|
| **First Steps** | Complete your first activity | 100 points |
| **Week Warrior** | Earn 500 points | 500 points |
| **Calorie Crusher** | Burn 1000 calories | 1000 calories |
| **Step Master** | Take 10,000 steps | 10,000 steps |
| **Fitness Champion** | Earn 5000 points | 5000 points |
| **Marathon Ready** | Complete 42km of activities | 4200 points |
| **Consistency King** | Log activities for 7 days straight | 700 points |
| **Health Guru** | Reach level 10 | 10,000 points |

## 🚀 Quick Start

### Installation
1. Clone or download this project
2. Navigate to the project directory
3. Run the application:

```bash
python main.py
```

### First Run
1. Create your user profile with personal details
2. Start logging your fitness activities
3. Watch your points accumulate and achievements unlock
4. Track your progress over time

## 📋 Usage Guide

### Creating Your Profile
When you first run the application, you'll be prompted to create a profile:
- Enter your name, age, weight, height, and gender
- The system will automatically calculate your BMI and BMR
- Your profile will be saved for future sessions

### Logging Activities
You can log various types of activities:
- **Running**: Track distance, time, and calories
- **Cycling**: Monitor cycling workouts
- **Swimming**: Log swimming sessions
- **Walking**: Count steps and distance
- **Gym Workouts**: Track strength training sessions
- **Yoga**: Log flexibility and mindfulness sessions

### Viewing Statistics
Access comprehensive statistics including:
- Total activities logged
- Total calories burned
- Total steps taken
- Total duration of activities
- Current level and points
- Unlocked achievements

### Progress Tracking
- View recent activities
- Monitor your fitness journey
- Track improvements over time
- Celebrate milestones and achievements

## 🛠️ Technical Details

### Requirements
- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

### Data Storage
- All data is automatically saved to `fitness_data.json`
- JSON format for easy portability and backup
- Automatic persistence between sessions

### Architecture
- **FitnessTracker**: Main class handling all tracking functionality
- **User**: User profile management with health calculations
- **Activity**: Individual activity tracking
- **Achievement**: Achievement system management
- **GamificationEngine**: Points and level calculation
- **CLIInterface**: Command-line interface for user interaction

## 📊 Example Usage

```python
# Create tracker instance
tracker = FitnessTracker()

# Create user profile
tracker.create_user("John Doe", 25, 70.0, 175.0, "male")

# Log activities
tracker.log_activity("Running", 30, 300, 5000)
tracker.log_activity("Cycling", 45, 400, 0)

# View statistics
stats = tracker.get_stats()
print(f"Total points: {stats['user']['points']}")
print(f"Current level: {stats['user']['level']}")
print(f"Achievements: {stats['achievements']}")
```

## 🔧 Customization

### Adding New Activity Types
Modify the activity type options in the CLI interface to include additional fitness activities.

### Adjusting Point Values
Modify the `calculate_points` method in `GamificationEngine` to adjust how points are awarded.

### Creating New Achievements
Add new achievements to the achievements list in `GamificationEngine` with custom requirements.

## 🎯 Future Enhancements

- **Web Interface**: Flask/Django web application
- **Mobile App**: React Native or Flutter mobile app
- **Social Features**: Friend challenges and leaderboards
- **Device Integration**: Connect with fitness trackers and smartwatches
- **Advanced Analytics**: Detailed charts and insights
- **Custom Goals**: Personalized fitness goals and challenges
- **Nutrition Tracking**: Add food logging and calorie counting
- **Workout Plans**: Pre-built workout routines and programs

## 🤝 Contributing

Feel free to contribute to this project by:
- Adding new features
- Improving the user interface
- Adding more achievement types
- Enhancing the gamification elements
- Creating additional visualization options

## 📄 License

This project is open source and available under the MIT License.

## 🙋‍♂️ Support

If you have any questions or need help getting started, feel free to open an issue or reach out for support.

---

**Happy tracking and stay healthy!** 🏃‍♂️💪
