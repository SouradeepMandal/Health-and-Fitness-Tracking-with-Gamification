#!/usr/bin/env python3
"""
Health and Fitness Tracking System with Gamification
Complete implementation with all features
"""

import json
import datetime
import os
from typing import Dict, List, Optional

class User:
    """User profile management"""
    
    def __init__(self, name: str, age: int, weight: float, height: float, gender: str):
        self.name = name
        self.age = age
        self.weight = weight  # kg
        self.height = height  # cm
        self.gender = gender
        self.points = 0
        self.level = 1
        self.achievements = []
    
    @property
    def bmi(self) -> float:
        height_m = self.height / 100
        return self.weight / (height_m ** 2)
    
    @property
    def bmr(self) -> float:
        if self.gender.lower() == 'male':
            return 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        else:
            return 10 * self.weight + 6.25 * self.height - 5 * self.age - 161
    
    def to_dict(self) -> Dict:
        return {
            "name": self.name,
            "age": self.age,
            "weight": self.weight,
            "height": self.height,
            "gender": self.gender,
            "points": self.points,
            "level": self.level,
            "achievements": self.achievements,
            "bmi": self.bmi,
            "bmr": self.bmr
        }

class Activity:
    """Fitness activity tracking"""
    
    def __init__(self, activity_type: str, duration: int, calories: int, steps: int = 0, date=None):
        self.activity_type = activity_type
        self.duration = duration  # minutes
        self.calories = calories
        self.steps = steps
        self.date = date or datetime.datetime.now()
    
    def to_dict(self) -> Dict:
        return {
            "activity_type": self.activity_type,
            "duration": self.duration,
            "calories": self.calories,
            "steps": self.steps,
            "date": str(self.date)
        }

class Achievement:
    """Achievement system"""
    
    def __init__(self, name: str, description: str, points_required: int, icon: str):
        self.name = name
        self.description = description
        self.points_required = points_required
        self.icon = icon
        self.unlocked = False
    
    def check_unlock(self, user_points: int) -> bool:
        return user_points >= self.points_required

class GamificationEngine:
    """Gamification features"""
    
    def __init__(self):
        self.achievements = [
            Achievement("First Steps", "Complete your first activity", 100, "👟"),
            Achievement("Week Warrior", "Earn 500 points", 500, "💪"),
            Achievement("Calorie Crusher", "Burn 1000 calories", 1000, "🔥"),
            Achievement("Step Master", "Take 10,000 steps", 1000, "🚶"),
            Achievement("Fitness Champion", "Earn 5000 points", 5000, "🏆"),
            Achievement("Marathon Ready", "Complete 42km of activities", 4200, "🏃"),
            Achievement("Consistency King", "Log activities for 7 days straight", 700, "👑"),
            Achievement("Health Guru", "Reach level 10", 10000, "🧘")
        ]
    
    def calculate_points(self, activity: Activity) -> int:
        """Calculate points based on activity"""
        base_points = activity.duration * 10
        bonus = 0
        
        if activity.calories > 200:
            bonus += 50
        if activity.steps > 5000:
            bonus += 100
        
        return base_points + bonus
    
    def get_level(self, points: int) -> int:
        """Calculate level based on points"""
        return (points // 1000) + 1
    
    def check_new_achievements(self, user: User) -> List[Achievement]:
        """Check for newly unlocked achievements"""
        new_achievements = []
        for achievement in self.achievements:
            if not achievement.unlocked and achievement.check_unlock(user.points):
                achievement.unlocked = True
                new_achievements.append(achievement)
        return new_achievements

class FitnessTracker:
    """Main fitness tracking system"""
    
    def __init__(self, data_file: str = "fitness_data.json"):
        self.data_file = data_file
        self.user = None
        self.activities: List[Activity] = []
        self.gamification = GamificationEngine()
        self.load_data()
    
    def create_user(self, name: str, age: int, weight: float, height: float, gender: str):
        """Create new user profile"""
        self.user = User(name, age, weight, height, gender)
        self.save_data()
    
    def log_activity(self, activity_type: str, duration: int, calories: int, steps: int = 0) -> Dict:
        """Log new fitness activity"""
        if not self.user:
            raise ValueError("No user profile created")
        
        activity = Activity(activity_type, duration, calories, steps)
        self.activities.append(activity)
        
        points = self.gamification.calculate_points(activity)
        self.user.points += points
        self.user.level = self.gamification.get_level(self.user.points)
        
        new_achievements = self.gamification.check_new_achievements(self.user)
        for achievement in new_achievements:
            self.user.achievements.append(achievement.name)
        
        self.save_data()
        
        return {
            "points_earned": points,
            "total_points": self.user.points,
            "level": self.user.level,
            "new_achievements": [a.name for a in new_achievements]
        }
    
    def get_stats(self) -> Dict:
        """Get comprehensive user statistics"""
        if not self.user:
            return {}
        
        total_calories = sum(a.calories for a in self.activities)
        total_steps = sum(a.steps for a in self.activities)
        total_duration = sum(a.duration for a in self.activities)
        
        recent_activities = [a.to_dict() for a in self.activities[-5:]]
        
        return {
            "user": self.user.to_dict(),
            "total_activities": len(self.activities),
            "total_calories": total_calories,
            "total_steps": total_steps,
            "total_duration": total_duration,
            "recent_activities": recent_activities,
            "achievements": self.user.achievements
        }
    
    def save_data(self):
        """Save data to JSON file"""
        if not self.user:
            return
        
        data = {
            "user": self.user.to_dict(),
            "activities": [a.to_dict() for a in self.activities]
        }
        
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_data(self):
        """Load data from JSON file"""
        if not os.path.exists(self.data_file):
            return
        
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
            
            if "user" in data:
                user_data = data["user"]
                self.user = User(
                    user_data["name"],
                    user_data["age"],
                    user_data["weight"],
                    user_data["height"],
                    user_data["gender"]
                )
                self.user.points = user_data.get("points", 0)
                self.user.level = user_data.get("level", 1)
                self.user.achievements = user_data.get("achievements", [])
            
            if "activities" in data:
                for act_data in data["activities"]:
                    activity = Activity(
                        act_data["activity_type"],
                        act_data["duration"],
                        act_data["calories"],
                        act_data["steps"],
                        datetime.datetime.fromisoformat(act_data["date"])
                    )
                    self.activities.append(activity)
                    
        except Exception as e:
            print(f"Error loading data: {e}")

class CLIInterface:
    """Command-line interface for the fitness tracker"""
    
    def __init__(self, tracker: FitnessTracker):
        self.tracker = tracker
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*50)
        print("🏃 HEALTH & FITNESS TRACKER 🏃")
        print("="*50)
        print("1. 👤 Create/Update Profile")
        print("2. 🏃 Log Activity")
        print("3. 📊 View Statistics")
        print("4. 🏆 View Achievements")
        print("5. 📈 View Progress")
        print("6. 💾 Save & Exit")
        print("="*50)
    
    def create_profile(self):
        """Create or update user profile"""
        print("\n👤 USER PROFILE")
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (cm): "))
        gender = input("Enter your gender (male/female): ")
        
        self.tracker.create_user(name, age, weight, height, gender)
        print("✅ Profile created successfully!")
    
    def log_activity_menu(self):
        """Log new activity"""
        if not self.tracker.user:
            print("❌ Please create a profile first!")
            return
        
        print("\n🏃 LOG ACTIVITY")
        print("1. Running")
        print("2. Cycling")
        print("3. Swimming")
        print("4. Walking")
        print("5. Gym Workout")
        print("6. Yoga")
        
        choice = input("Choose activity type: ")
        activity_types = {
            "1": "Running",
            "2": "Cycling",
            "3": "Swimming",
            "4": "Walking",
            "5": "Gym Workout",
            "6": "Yoga"
        }
        
        if choice not in activity_types:
            print("❌ Invalid choice!")
            return
        
        activity_type = activity_types[choice]
        duration = int(input("Enter duration (minutes): "))
        calories = int(input("Enter calories burned: "))
        steps = int(input("Enter steps taken (0 if not applicable): "))
        
        result = self.tracker.log_activity(activity_type, duration, calories, steps)
        
        print(f"\n✅ Activity logged!")
        print(f"Points earned: {result['points_earned']}")
        print(f"Total points: {result['total_points']}")
        print(f"Level: {result['level']}")
        
        if result['new_achievements']:
            print(f"🏆 New achievements unlocked: {', '.join(result['new_achievements'])}")
    
    def view_stats(self):
        """View user statistics"""
        if not self.tracker.user:
            print("❌ Please create a profile first!")
            return
        
        stats = self.tracker.get_stats()
        
        print("\n📊 USER STATISTICS")
        print("="*30)
        print(f"Name: {stats['user']['name']}")
        print(f"Age: {stats['user']['age']}")
        print(f"Weight: {stats['user']['weight']} kg")
        print(f"Height: {stats['user']['height']} cm")
        print(f"BMI: {stats['user']['bmi']:.2f}")
        print(f"BMR: {stats['user']['bmr']:.0f} calories/day")
        print(f"Level: {stats['user']['level']}")
        print(f"Points: {stats['user']['points']}")
        print(f"Total Activities: {stats['total_activities']}")
        print(f"Total Calories Burned: {stats['total_calories']}")
        print(f"Total Steps: {stats['total_steps']}")
        print(f"Total Duration: {stats['total_duration']} minutes")
    
    def view_achievements(self):
        """View achievements"""
        if not self.tracker.user:
            print("❌ Please create a profile first!")
            return
        
        stats = self.tracker.get_stats()
        
        print("\n🏆 ACHIEVEMENTS")
        print("="*30)
        if stats['achievements']:
            for achievement in stats['achievements']:
                print(f"✅ {achievement}")
        else:
            print("No achievements unlocked yet. Keep going!")
    
    def view_progress(self):
        """View recent activities"""
        if not self.tracker.user:
            print("❌ Please create a profile first!")
            return
        
        stats = self.tracker.get_stats()
        
        print("\n📈 RECENT ACTIVITIES")
        print("="*30)
        if stats['recent_activities']:
            for activity in stats['recent_activities']:
                print(f"{activity['activity_type']}: {activity['duration']} min, {activity['calories']} cal")
        else:
            print("No recent activities")
    
    def run(self):
        """Main application loop"""
        print("🎉 Welcome to Health & Fitness Tracker with Gamification! 🎉")
        
        # Load existing data
        if self.tracker.user:
            print(f"Welcome back, {self.tracker.user.name}!")
        
        while True:
            self.display_menu()
            choice = input("Enter your choice: ")
            
            if choice == '1':
                self.create_profile()
            elif choice == '2':
                self.log_activity_menu()
            elif choice == '3':
                self.view_stats()
            elif choice == '4':
                self.view_achievements()
            elif choice == '5':
                self.view_progress()
            elif choice == '6':
                self.tracker.save_data()
                print("💾 Data saved successfully!")
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    tracker = FitnessTracker()
    interface = CLIInterface(tracker)
    interface.run()
