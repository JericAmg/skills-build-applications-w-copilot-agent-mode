from rest_framework import serializers
from .models import User, Team, Activity, Leaderboard, Workout
from bson import ObjectId


class UserSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'email', 'name', 'superhero_name', 'profile_picture_url', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_id(self, obj):
        if obj.id and isinstance(obj.id, ObjectId):
            return str(obj.id)
        return obj.id


class TeamSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = Team
        fields = ['id', 'name', 'description', 'logo_url', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_id(self, obj):
        if obj.id and isinstance(obj.id, ObjectId):
            return str(obj.id)
        return obj.id


class ActivitySerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = Activity
        fields = ['id', 'user_email', 'activity_type', 'duration_minutes', 'calories_burned', 'distance_km', 'intensity', 'date', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_id(self, obj):
        if obj.id and isinstance(obj.id, ObjectId):
            return str(obj.id)
        return obj.id


class LeaderboardSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = Leaderboard
        fields = ['id', 'user_email', 'team_name', 'total_calories', 'total_activities', 'rank', 'updated_at']
        read_only_fields = ['updated_at']

    def get_id(self, obj):
        if obj.id and isinstance(obj.id, ObjectId):
            return str(obj.id)
        return obj.id


class WorkoutSerializer(serializers.ModelSerializer):
    id = serializers.SerializerMethodField()

    class Meta:
        model = Workout
        fields = ['id', 'name', 'description', 'difficulty', 'duration_minutes', 'exercises', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_id(self, obj):
        if obj.id and isinstance(obj.id, ObjectId):
            return str(obj.id)
        return obj.id
