from django.core.management.base import BaseCommand
from django.utils import timezone
from api.models import User, Team, Activity, Leaderboard, Workout
import hashlib


class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting database population...'))

        # Delete existing data
        self.stdout.write('Clearing existing data...')
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create teams
        self.stdout.write('Creating teams...')
        team_marvel = Team.objects.create(
            name='Team Marvel',
            description='The Marvel Universe superheroes team',
            logo_url='https://via.placeholder.com/150?text=Marvel'
        )
        
        team_dc = Team.objects.create(
            name='Team DC',
            description='The DC Universe superheroes team',
            logo_url='https://via.placeholder.com/150?text=DC'
        )

        # Create Marvel users
        self.stdout.write('Creating Marvel superheroes...')
        marvel_heroes = [
            {'name': 'Peter Parker', 'superhero_name': 'Spider-Man', 'email': 'peter.parker@marvel.com'},
            {'name': 'Tony Stark', 'superhero_name': 'Iron Man', 'email': 'tony.stark@marvel.com'},
            {'name': 'Steve Rogers', 'superhero_name': 'Captain America', 'email': 'steve.rogers@marvel.com'},
            {'name': 'Thor Odinson', 'superhero_name': 'Thor', 'email': 'thor.odinson@marvel.com'},
            {'name': 'Natasha Romanoff', 'superhero_name': 'Black Widow', 'email': 'natasha.romanoff@marvel.com'},
        ]

        marvel_users = []
        for hero in marvel_heroes:
            user = User.objects.create(
                name=hero['name'],
                superhero_name=hero['superhero_name'],
                email=hero['email'],
                password_hash=hashlib.sha256('password123'.encode()).hexdigest(),
                profile_picture_url=f"https://via.placeholder.com/150?text={hero['superhero_name']}"
            )
            marvel_users.append(user)

        # Create DC users
        self.stdout.write('Creating DC superheroes...')
        dc_heroes = [
            {'name': 'Clark Kent', 'superhero_name': 'Superman', 'email': 'clark.kent@dc.com'},
            {'name': 'Bruce Wayne', 'superhero_name': 'Batman', 'email': 'bruce.wayne@dc.com'},
            {'name': 'Diana Prince', 'superhero_name': 'Wonder Woman', 'email': 'diana.prince@dc.com'},
            {'name': 'Barry Allen', 'superhero_name': 'The Flash', 'email': 'barry.allen@dc.com'},
            {'name': 'Arthur Curry', 'superhero_name': 'Aquaman', 'email': 'arthur.curry@dc.com'},
        ]

        dc_users = []
        for hero in dc_heroes:
            user = User.objects.create(
                name=hero['name'],
                superhero_name=hero['superhero_name'],
                email=hero['email'],
                password_hash=hashlib.sha256('password123'.encode()).hexdigest(),
                profile_picture_url=f"https://via.placeholder.com/150?text={hero['superhero_name']}"
            )
            dc_users.append(user)

        # Create activities for Marvel users
        self.stdout.write('Creating activities for Marvel team...')
        activity_types = ['running', 'cycling', 'swimming', 'strength']
        for i, user in enumerate(marvel_users):
            for j in range(3):
                Activity.objects.create(
                    user_email=user.email,
                    activity_type=activity_types[j % len(activity_types)],
                    duration_minutes=30 + (i * 5) + (j * 10),
                    calories_burned=200 + (i * 30) + (j * 20),
                    distance_km=2.5 + (j * 0.5),
                    intensity='high' if j % 2 == 0 else 'moderate',
                    date=timezone.now()
                )

        # Create activities for DC users
        self.stdout.write('Creating activities for DC team...')
        for i, user in enumerate(dc_users):
            for j in range(3):
                Activity.objects.create(
                    user_email=user.email,
                    activity_type=activity_types[(j + 1) % len(activity_types)],
                    duration_minutes=35 + (i * 5) + (j * 10),
                    calories_burned=220 + (i * 30) + (j * 20),
                    distance_km=3.0 + (j * 0.5),
                    intensity='high' if j % 2 == 1 else 'moderate',
                    date=timezone.now()
                )

        # Create leaderboard entries for Marvel
        self.stdout.write('Creating leaderboard entries for Marvel team...')
        rank = 1
        for user in marvel_users:
            total_activities = Activity.objects.filter(user_email=user.email).count()
            total_calories = sum(a.calories_burned for a in Activity.objects.filter(user_email=user.email))
            
            Leaderboard.objects.create(
                user_email=user.email,
                team_name=team_marvel.name,
                total_calories=total_calories,
                total_activities=total_activities,
                rank=rank
            )
            rank += 1

        # Create leaderboard entries for DC
        self.stdout.write('Creating leaderboard entries for DC team...')
        rank = 1
        for user in dc_users:
            total_activities = Activity.objects.filter(user_email=user.email).count()
            total_calories = sum(a.calories_burned for a in Activity.objects.filter(user_email=user.email))
            
            Leaderboard.objects.create(
                user_email=user.email,
                team_name=team_dc.name,
                total_calories=total_calories,
                total_activities=total_activities,
                rank=rank
            )
            rank += 1

        # Create sample workouts
        self.stdout.write('Creating sample workouts...')
        workouts = [
            {
                'name': 'Superhero Strength Training',
                'description': 'Build superhuman strength with this intense workout',
                'difficulty': 'advanced',
                'duration_minutes': 60,
                'exercises': ['Push-ups', 'Squats', 'Deadlifts', 'Pull-ups']
            },
            {
                'name': 'Speed Training for Heroes',
                'description': 'Develop lightning-fast reflexes',
                'difficulty': 'intermediate',
                'duration_minutes': 45,
                'exercises': ['Box jumps', 'Sprint intervals', 'Agility ladder', 'High knees']
            },
            {
                'name': 'Flexibility and Agility',
                'description': 'Improve flexibility and dodge like a superhero',
                'difficulty': 'beginner',
                'duration_minutes': 30,
                'exercises': ['Yoga flow', 'Stretching', 'Balance exercises', 'Mobility work']
            },
            {
                'name': 'Endurance Challenge',
                'description': 'Build superhuman endurance',
                'difficulty': 'advanced',
                'duration_minutes': 90,
                'exercises': ['Long distance running', 'Cycling', 'Swimming', 'Cross-training']
            },
        ]

        for workout_data in workouts:
            Workout.objects.create(
                name=workout_data['name'],
                description=workout_data['description'],
                difficulty=workout_data['difficulty'],
                duration_minutes=workout_data['duration_minutes'],
                exercises=workout_data['exercises']
            )

        self.stdout.write(self.style.SUCCESS('Database population completed successfully!'))
        self.stdout.write(f'Created {len(marvel_users) + len(dc_users)} users')
        self.stdout.write(f'Created {Activity.objects.count()} activities')
        self.stdout.write(f'Created {Leaderboard.objects.count()} leaderboard entries')
        self.stdout.write(f'Created {Workout.objects.count()} workouts')
