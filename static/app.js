function update(data)
	{
		opp_data = "";
		$("#winner").html("");
		$(".rock, .paper, .scissors").html("");
		$(".rock, .paper, .scissors").prop("disabled",true);
		if (data["winner"] != "none")
		{
			$("#winner").html(data.winner);
			$("#new").prop("disabled",false);
		}
		if (data[$("#player").html()] == "none")
		{
			$("#player_rock, #player_paper, #player_scissors").prop("disabled",false);		
		}
		else
		{
			opp_data = "X";
		}
		if ($("#player").html() == "blue")
		{
			$("#player_"+data.blue).html("X");
			$("#opp_"+data.red).html(opp_data);
		}
		else
		{
			$("#player_"+data.red).html("X");
			$("#opp_"+data.blue).html(opp_data);
		}
			
	}


$( document ).ready(function() 
	{
		$.get("/game/",{},update);
		$("#new").click(
			function()
			{
				$.post("/game/",{"new":"new"},update);
			}
		)
		$(".rock, .paper, .scissors").click(
			function(e)
			{
				var player = $("#player").html(); //player == "red" or player == "blue"
				var play = $(this).attr("class"); //play == "rock" or ...
				$.post("/game/",{"player":player,"play":play},update);
			}
		);
	}
);

setInterval(function(){$.get("/game/",{},update);},3000);
