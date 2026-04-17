from django.views import View
from django.shortcuts import render
from django.http import JsonResponse

player = {"red": "none", "blue": "none"}
winner = "none"


class Red(View):
    def get(self, request):
        return render(request, "player.html", {"player": "red", "opponent": "blue"})


class Blue(View):
    def get(self, request):
        return render(request, "player.html", {"player": "blue", "opponent": "red"})


class Game(View):
    def get(self, request):
        global winner
        global player
        return JsonResponse({"red": player["red"], "blue": player["blue"], "winner": winner});

    def post(self, request):
        global winner
        global player
        if request.POST.get("player", "none") != "none":
            player[request.POST["player"]] = request.POST["play"]
        if request.POST.get("new", "none") == "new":
            if winner != "none":
                winner = "none"
                player["red"] = "none"
                player["blue"] = "none"
        if player["red"] == "rock" and player["blue"] == "scissors" \
                or player["red"] == "scissors" and player["blue"] == "paper" \
                or player["red"] == "paper" and player["blue"] == "rock":
            winner = "red"
        elif player["blue"] == "rock" and player["red"] == "scissors" \
                or player["blue"] == "scissors" and player["red"] == "paper" \
                or player["blue"] == "paper" and player["red"] == "rock":
            winner = "blue"
        elif player["blue"] != "none" and player["red"] != "none":
            winner = "tie"
        else:
            winner = "none"
        return JsonResponse({"red": player["red"], "blue": player["blue"], "winner": winner});


class Home(View):
    def get(self, request):
        return render(request, "home.html", {})


from django.shortcuts import render

# Create your views here.
