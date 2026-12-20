import json
import random
import math

with open("First_Tournament_Buccaneers_hitters.json", "r", encoding="utf-8") as file:
    awaydata = json.load(file)

with open("First_Tournament_Copperheads_hitters.json", "r", encoding="utf-8") as file:
    homedata = json.load(file)

with open("First_Tournament_Buccaneers_pitchers.json", "r", encoding="utf-8") as file:
    awaypitch = json.load(file)

with open("First_Tournament_Copperheads_pitchers.json", "r", encoding="utf-8") as file:
    homepitch = json.load(file)

with open("defense_rating.json", "r", encoding="utf-8") as file:
    defenseratingjson = json.load(file)

with open("e_rating.json", "r", encoding="utf-8") as file:
    eratingjson = json.load(file)
    
basepath = [0,0,0]


def getlineup_json(jsondata, lineup, pitcherarm, pitcherbalance):
	lineuporder = []
	positions = ["C", "1B", "2B", "SS", "3B", "LF", "CF", "RF", "DH"]
	stratpositions = ["s_ca", "s_1b", "s_2b", "s_ss","s_3b", "s_lf", "s_cf", "s_rf", "s_dh"]
	count = 0
	while count < 9:
		fillin = [{"ID": 0, "Position": "", "Bats": "", "s_bal": "E", "s_obtbvr": 0, "s_obtbvl": 0, "s_ca": 599, "s_1b": 599, "s_2b": 599, "s_ss": 599, "s_3b": 599, "s_lf": 599, "s_cf": 599, "s_rf": 599}]
		lineup = lineup_assignposition_json(lineup, jsondata, pitcherarm, pitcherbalance, fillin, positions[count], stratpositions[count])
		count += 1
    	
	'''
	for player in jsondata:
		if player["s_ca"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "C")
		elif player["s_1b"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "1B")
		elif player["s_2b"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "2B")
		elif player["s_ss"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "SS")
		elif player["s_3b"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "3B")
		elif player["s_lf"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "LF")
		elif player["s_cf"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "CF")
		elif player["s_rf"] != None and player['Position'] == "":
			lineup = lineup_assignposition(lineup, player, pitcherarm, pitcherbalance, fillin, "RF")
	'''

	count = 1
	while count < 10:
		fillin = [{"ID": 0, "Position": "", "Bats": "", "s_bal": "E", "s_obtbvr": 0, "s_obvrhp": 0, "s_obtbvl": 0, 
		"s_obvlhp": 0, "s_spd": 0, "s_hitvlhp": 0, 's_dpvlhp': 100, "s_hitvrhp": 0, 's_dpvrhp': 100, "s_hrvlhp": 0,
		"s_hrvrhp": 0, "x": 0, "Lineup": 0}]
		#print("COUNT:", count)
		#print("LINEUP:", lineuporder)
		if count == 1:
			previousbat = "X"
		else:
			previousbat = lineuporder[-1]["Bats"]

		if count == 1:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obvlhp", "s_obvrhp", "x", "x", "x", "x")
		elif count == 2:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_hitvlhp", "s_hitvrhp", "s_dpvlhp", "s_dpvrhp", "x", "x")
		elif count == 3:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 4:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 5:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 6:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 7:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 8:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
		elif count == 9:
			player = lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, "s_spd", "s_obtbvl", "s_obtbvr", "x", "x", "x", "x")
			#print("SELECTED:", count, player['LastName'] if player else None)
		if player is not None:
			lineuporder.append(player)
		count += 1

	return lineuporder
	#lineup.append(player)

def lineup_assignposition_json(lineup, jsondata, pitcherarm, pitcherbalance, fillin, position, stratposition):
	if position != "DH":
		while fillin[0]['ID'] == 0:
			for player in jsondata:
				if player[stratposition] != None and player['Position'] == "":
					if (position == "1B" or position == "LF" or position == "RF" or position == "C") and player[stratposition] < 415:
						if pitcherarm == "L":
							if (fillin[0][stratposition] >= 300 and (player['s_obtbvl'] - fillin[0]['s_obtbvl'] >= 25)) or (fillin[0][stratposition] < 300 and ((player['s_obtbvl'] - fillin[0]['s_obtbvl']) >= 10)):
								fillin[0] = player
						else:
							if (fillin[0][stratposition] >= 300 and (player['s_obtbvr'] - fillin[0]['s_obtbvr'] >= 25)) or (fillin[0][stratposition] < 300 and ((player['s_obtbvr'] - fillin[0]['s_obtbvr']) >= 10)):
								fillin[0] = player
					elif (position == "2B" or position == "SS" or position == "3B" or position == "CF") and player[stratposition] < 310:
						if pitcherarm == "R":
							if (fillin[0][stratposition] >= 300 and (player['s_obtbvl'] - fillin[0]['s_obtbvl'] >= 25)) or (fillin[0][stratposition] < 225 and ((player['s_obtbvl'] - fillin[0]['s_obtbvl']) >= 10)):
								fillin[0] = player
						else:
							if (fillin[0][stratposition] >= 300 and (player['s_obtbvr'] - fillin[0]['s_obtbvr'] >= 25)) or (fillin[0][stratposition] < 225 and ((player['s_obtbvr'] - fillin[0]['s_obtbvr']) >= 10)):
								fillin[0] = player
					else:
						if (fillin[0]['ID'] == 0):
							fillin[0] = player
			if fillin[0]['ID'] == 0:
				print(f"{position} - Failed to find hitter")
				fillin[0]['ID'] = 100000

	else:
		for player in jsondata:
			#print(f"DH CHECK - Position: {player['Position']} - PitcherArm: {pitcherarm} - Fillin: {fillin[0]['s_obtbvl']} - Player: {player['s_obtbvl']}")
			if player['Position'] == "" and pitcherarm == "L" and fillin[0]['s_obtbvl'] < player['s_obtbvl']:
				fillin[0] = player
			elif player['Position'] == "" and pitcherarm == "R" and fillin[0]['s_obtbvr'] < player['s_obtbvr']:
				fillin[0] = player
		if fillin[0]['ID'] == 0:
			print(f"{position} - Failed to find hitter")
    	
	for player in jsondata:
		if player['ID'] == fillin[0]['ID']:
			player['Position'] = position
			lineup.append(player)

	return lineup

def lineup_order_json(lineup, jsondata, lineuporder, pitcherarm, fillin, count, previousbat, spd, cat1l, cat1r, cat2l, cat2r, cat3l, cat3r):
	for player in lineup:
		if cat2l == "x" and cat2r == "x":
			xl = 0
			xr = 0
		else:
			xl = player[cat2l]
			xr = player[cat2r]
		if count in player['Lineup'] and not any(x['ID'] == player['ID'] for x in lineuporder):
			x = random.randint(1, 100)
			if (count < 3 or count > 7):
				if x <= 20 and player['s_spd'] >= fillin[0]['s_spd']:
					fillin[0] = player
					#Note: get returns the second parameter '0', if cat2l does not exist as a key
				elif pitcherarm == "L" and (player[cat1l] - xl) > (fillin[0][cat1l] - fillin[0].get(cat2l, 0)):
					fillin[0] = player
				elif pitcherarm == "R" and (player[cat1r] - xr) > (fillin[0][cat1r] - fillin[0].get(cat2r, 0)):
					fillin[0] = player
			elif (count > 2 and count < 6):
				if x <= 20 and pitcherarm == "L" and player['s_hrvlhp'] >= fillin[0]['s_hrvlhp']:
					fillin[0] = player
				elif x <= 20 and pitcherarm == "R" and player['s_hrvrhp'] >= fillin[0]['s_hrvrhp']:
					fillin[0] = player
				elif pitcherarm == "L" and (player[cat1l] - xl) > (fillin[0][cat1l] - fillin[0].get(cat2l, 0)):
					fillin[0] = player
				elif pitcherarm == "R" and (player[cat1r] - xr) > (fillin[0][cat1r] - fillin[0].get(cat2r, 0)):
					fillin[0] = player
			else:
				if pitcherarm == "L" and (player[cat1l] - xl) > (fillin[0][cat1l] - fillin[0].get(cat2l, 0)):
					fillin[0] = player
				elif pitcherarm == "R" and (player[cat1r] - xr) > (fillin[0][cat1r] - fillin[0].get(cat2r, 0)):
					fillin[0] = player

	if fillin[0]['ID'] == 0:
	#print(f"Lineup Slot {count} - Failed to get player")
		for player in lineup:
			if not any(x['ID'] == player['ID'] for x in lineuporder):
				if pitcherarm == "L" and player['s_obtbvl'] > fillin[0]['s_obtbvl']:
					fillin[0] = player
				elif pitcherarm == "R" and player['s_obtbvr'] > fillin[0]['s_obtbvr']:
					fillin[0] = player

	for player in lineup:
		if player['ID'] == fillin[0]['ID']:
			return player

def getlineup(jsondata, lineup, firstname, lastname, pitcherarm, pitcherbalance):
	print(f"Determine positions for lineup vs {firstname} {lastname} ({pitcherarm})")
	positions = ["C", "1B", "2B", "SS", "3B", "LF", "CF", "RF", "DH"]
	stratpositions = ["s_ca", "s_1b", "s_2b", "s_ss","s_3b", "s_lf", "s_cf", "s_rf", "LastName"]
	count = 0
	menuid = []
	selected = []
	confirm = True
	while confirm:
		for pos in positions:
			menucount = 1
			print(f"Please select a player to play {pos}") 
			for player in jsondata:
			#print(f"test - {player['LastName']} - {player[stratpositions[count]]}")
				if player[stratpositions[count]] != None and player['ID'] not in selected:
					print(f"{menucount}. {player['FirstName']} {player['LastName']} - {pos}: {player[stratpositions[count]]}")
					menuid.append(player['ID'])
					menucount += 1
			count += 1
			verify = True
			while verify:
				choice = int(input(f"Type in the number of the player 1 - {menucount - 1}: "))
				if choice >= 1 and choice <= menucount:
					verify = False
				else:
					print("Invalid selection.  Try again")
			for player in jsondata:
				if player['ID'] == menuid[choice - 1]:
					player['GamePosition'] = pos
					lineup.append(player)
					selected.append(player['ID'])
			menuid = []
			print("")
			print("")
		print('------------------')

		count = 0
		print("Defense positions")
		for pos in positions:
			print(f"{pos} {lineup[count]['FirstName']} {lineup[count]['LastName']}")
			count += 1

		confirmchoice = input("Does this correct? (Y/n)")
		if confirmchoice == "Y" or confirmchoice == "y":
			confirm = False
		else:
			lineup = []
			selected = []
			menuid = []
			count = 0
    	
	lineup = getlineuporder(lineup, firstname, lastname, pitcherarm)		
	return lineup

def getlineuporder(lineup, firstname, lastname, pitcherarm):
	print("")
	print("")
	print("-------------------------")
	print(f"Determine lineup order for lineup vs {firstname} {lastname} ({pitcherarm})")
	ordernouns = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"]
	count = 0
	menuid = []
	selected = []
	newlineup = []
	confirm = True
	while confirm:
		for order in ordernouns:
			menucount = 1
			if count > 0:
				print("Current Lineup")
				for playerx in newlineup:
					print(f"({playerx['Bats']}) {playerx['FirstName']} {playerx['LastName']}")
			print("")		
			print(f"Please select a player to hit {order}")

			for player in lineup:
			#print(f"test - {player['LastName']} - {player[stratpositions[count]]}")
				if player['ID'] not in selected:
					print(f"{menucount}. {player['GamePosition']} {player['FirstName']} {player['LastName']} ({player['Bats']})")
					menuid.append(player['ID'])
					menucount += 1
			count += 1
			verify = True
			while verify:
				choice = int(input(f"Type in the number of the player 1 - {menucount - 1}: "))
				if choice >= 1 and choice <= menucount:
					verify = False
				else:
					print("Invalid selection.  Try again")
			for player in lineup:
				if player['ID'] == menuid[choice - 1]:
					newlineup.append(player)
					selected.append(player['ID'])
			menuid = []
			print("")
			print("")
		print('------------------')

		count = 0
		lineupcount = 1
		print("Lineup")
		for player in newlineup:
			print(f"{lineupcount} {player['FirstName']} {player['LastName']}")
			count += 1
			lineupcount += 1

		confirmchoice = input("Does this correct? (Y/n)")
		if confirmchoice == "Y" or confirmchoice == "y":
			confirm = False
		else:
			newlineup = []
			selected = []
			menuid = []
			count = 0
    	
    		
	return newlineup

def setcurrentdefense(defense, lineup, pitcher):
	for player in lineup:
		if player['Position'] != "DH":
			rangerating = 0
			erating = 0
			arm = 0
			arydefense = player['Position'].lower()
			if arydefense == "c":
				arydefense = "ca"
			defensestring = "s_" + arydefense
			rangerating = player[defensestring] // 100
			erating = player[defensestring] % 100
			arm = 0
			arminit = player['s_fielding'].split("(")

			# The if here is a check if the player even has an arm.  IF this is an infielder, arm would just be 0.
			if len(arminit) > 1:
				armarray = arminit[1].split(")")
				arm = int(armarray[0])
			if arydefense == "ca":
				arydefense = "c"
			defense.append({"ID": player['ID'], "FirstName": player['FirstName'], "LastName": player['LastName'], "Position": arydefense, "Range": rangerating, "ERating": erating, "Arm": arm})
			rangerating = 0
			erating = 0
			arm = 0

	defsplit = pitcher['s_field'].split("-")
	rangerating = int(defsplit[0])
	erating = int(defsplit[1])
	hold = pitcher['s_ho']
	defense.append({"ID": pitcher['ID'], "FirstName": pitcher['FirstName'], "LastName": pitcher['LastName'], "Position": "p", "Range": rangerating, "ERating": erating, "Arm": arm})

	return defense

def getbench(jsondata, lineup, bench):
	for player in jsondata:
		benchbool = True
		for playerchk in lineup:
			if player['ID'] == playerchk['ID']:
				benchbool = False
		if benchbool:
			bench.append(player)
	return bench

def getbullpen(jsondata, startingpitcher, bullpen):
	for player in jsondata:
		if "R" in player['s_endurance'] and player['ID'] != startingpitcher['ID']:
			bullpen.append(player)
	return bullpen

def extrabases(player):
	# AGAINST RIGHT-HANDED PITCHERS

	hr = player['s_hrvrhp']
	h = round(player['s_hitvrhp'] - hr, 4)
	tb = round(player['s_tbvrhp'] - (hr * 4), 4)

	# h = Hits excluding home runs
	# tb = Total bases excluding home runs
	# Every non-HR hit must contribute 1 to 3 total bases

	if h <= 0:
		# No non-home-run hits available
		single = 0
		double = 0
		triple = 0

	elif tb < h:
		# Not enough total bases to support the hits
		# Preserve hits by making them all singles
		single = h
		double = 0
		triple = 0
		print("WARNING vs RHP: TB less than hits", player['LastName'])

	elif tb > (3 * h):
		# Too many total bases for the available hits
		# Even all triples cannot reach the original TB
		single = 0
		double = 0
		triple = h
		print("WARNING vs RHP: TB exceeds maximum", player['LastName'])

	else:
		# Calculate extra bases from non-home-run hits
		extra = tb - h

		# Initial distribution - 10:1 doubles to triples
		# Each double adds 1 extra base
		# Each triple adds 2 extra bases
		# 10 doubles + 1 triple = 12 extra bases

		triple = extra / 12
		double = triple * 10
		single = h - double - triple

		# Enforce minimum of 1 single when possible
		# With 1 single, maximum TB = 3*h - 2
		if single < 1 and h >= 1 and tb <= (3 * h - 2):
			single = 1
			triple = tb - (2 * h) + single
			double = (3 * h) - tb - (2 * single)

		elif single < 0:
			# Not enough hits to preserve the 10:1 ratio
			# Allow zero singles while preserving HIT and TB
			single = 0
			triple = tb - (2 * h)
			double = (3 * h) - tb

	# Round final calculations
	single = round(single, 1)
	double = round(double, 1)
	triple = round(triple, 1)

	player['s_sivrhp'] = single
	player['s_dovrhp'] = double
	player['s_trvrhp'] = triple


	# AGAINST LEFT-HANDED PITCHERS

	hr = player['s_hrvlhp']
	h = round(player['s_hitvlhp'] - hr, 4)
	tb = round(player['s_tbvlhp'] - (hr * 4), 4)

	# h = Hits excluding home runs
	# tb = Total bases excluding home runs

	if h <= 0:
		# No non-home-run hits available
		single = 0
		double = 0
		triple = 0

	elif tb < h:
		# Not enough total bases to support the hits
		single = h
		double = 0
		triple = 0
		print("WARNING vs LHP: TB less than hits", player['LastName'])

	elif tb > (3 * h):
		# Too many total bases for the available hits
		single = 0
		double = 0
		triple = h
		print("WARNING vs LHP: TB exceeds maximum", player['LastName'])

	else:
		# Calculate extra bases from non-home-run hits
		extra = tb - h

		# Initial distribution - 10:1 doubles to triples
		triple = extra / 12
		double = triple * 10
		single = h - double - triple

		# Enforce minimum of 1 single when possible
		if single < 1 and h >= 1 and tb <= (3 * h - 2):
			single = 1
			triple = tb - (2 * h) + single
			double = (3 * h) - tb - (2 * single)

		elif single < 0:
			# Allow zero singles while preserving HIT and TB
			single = 0
			triple = tb - (2 * h)
			double = (3 * h) - tb

	# Round final calculations
	single = round(single, 1)
	double = round(double, 1)
	triple = round(triple, 1)

	player['s_sivlhp'] = single
	player['s_dovlhp'] = double
	player['s_trvlhp'] = triple

	return player
    
def lookup (x, type, category):
	if type == "H":
		for player in awaydata:
			if player['ID'] == x:
				return player[category]
		
		for player in homedata:
			if player['ID'] == x:
				return player[category]

	else:
		for player in awaypitch:
			if player['ID'] == x:
				return player[category]
		
		for player in homepitch:
			if player['ID'] == x:
				return player[category]

def defenseformation(player):
	lowerposition = player['Position'].lower()
	defensearray = [lowerposition,0,0,0]
	functionposition = "s_" + player['Position'].lower()
	if player['Position'] == "C":
		functionposition = "s_ca"
	elif player['Position'] == "P":
		functionposition = "s_p"


	#Get defenses.  // 100 gives the hundreds portion, discarding the remainder.
	#% 100 gives the remainder after division by 100.

	if player['Position'] != "P":
		rangerating = player[functionposition] // 100
		erating = player[functionposition] % 100
		arm = 0
		arminit = player['s_fielding'].split("(")

		# The if here is a check if the player even has an arm.  IF this is an infielder, arm would just be 0.
		if len(arminit) > 1:
			armarray = arminit[1].split(")")
			arm = int(armarray[0])
	else:
		rangerating = 3
		erating = 14
		arm = int(player['s_ho'])

	return defensearray
    
def diceroll (bat, pitch, score, oppscore, inning, outs, currentdefense, tired):
	global pitchrolls, hitterrolls, tiredhits

	infielddefense = 0
	nocatch = True
	catchflag = True
	while nocatch:
		nocatch = True
		print("")
		print(lookup(basepath[0],"H","LastName"), lookup(basepath[1],"H","LastName"), lookup(basepath[2],"H","LastName"))

		hold = holdchoice(pitch, basepath, score, oppscore, inning, outs, currentdefense)
		if outs < 2:
			infielddefense = infielddefensechoice(bat, pitch, basepath, score, oppscore, inning, hold)


		if (basepath[0] > 0 and basepath[1] == 0) or (basepath[1] > 0 and basepath[2] == 0):
			outs = stealing(outs,currentdefense,hold)
			if outs == 3:
				return outs

		hitlastname = bat['LastName']
		if tired:
			tiredroll = random.randint(1, 108)
		else:
			tiredroll = 109
		x = random.randint(1, 108)
		# PITCHER CARD
		if random.randint(1,1000) <= 500:
			#pitchrolls += 1
			#rollresult = "P" + str(x)
			#pitchrollslist.append(rollresult)
			if pitch['Throws'] == "R":
				batside = "L"
				if (pitch['s_bpvrhp'] == "w"):
					diamond = -1
				else:
					diamond = int(pitch['s_bpvrhp'])
				k = pitch['s_sovrhp']
				bb = pitch['s_bbvrhp']
				si = pitch['s_sivrhp']
				do = round(pitch['s_dovrhp'], 1)
				tr = round(pitch['s_trvrhp'], 1)
				hr = pitch['s_hrvrhp']
				gidp = pitch['s_dpvrhp']
			else:
				batside = "R"
				if (pitch['s_bpvlhp'] == "w"):
					diamond = -1
				else:
					diamond = int(pitch['s_bpvlhp'])
				k = pitch['s_sovlhp']
				bb = pitch['s_bbvlhp']
				si = pitch['s_sivlhp']
				do = round(pitch['s_dovlhp'],1)
				tr = round(pitch['s_trvlhp'],1)
				hr = pitch['s_hrvlhp']
				gidp = pitch['s_dpvlhp']
			
			lastname = pitch['LastName']
			id = pitch['ID']
			defensex = 30	

			scope = [k, 
			(k + bb), 
			(k + bb + si),
			(k + bb + si + hr),
			(k + bb + si + hr + gidp),
			(k + bb + si + hr + gidp + do),
			(k + bb + si + hr + gidp + do + tr),
			(k + bb + si + hr + gidp + do + tr + defensex),
			]

			#debuglist = [(k + bb), (k + bb + si), (k + bb + si + hr), (k + bb + si + hr + gidp), (k + bb + si + hr + gidp + do), (k + bb + si + hr + gidp + do + tr), (k + bb + si + hr + gidp + do + tr + defensex)]

			
			'''
			if x > 0 and x <= scope[0]:
				print(bat['LastName'], "Strikeout")
			elif x > scope[0] and x <= scope[1]:
				print(bat['LastName'], "Walk")
			elif x > scope[1] and x <= scope[2]:
				print(bat['LastName'], "Single")
			elif x > scope[2] and x <= scope[3]:
				print(bat['LastName'], "Home Run")
			else:
				print(bat['LastName'], "Groundout")
			'''
			
			diamondx = random.randint(1, 108)
			diamondcheck = True
			if diamondx <= diamond:
				if random.randint(1,20) < 11:
					homerun(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "HR", "hitter")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					box_score(bat, pitch, basepath, "HR", "pitcher")
					tiredhits += 1
					print(hitlastname, "*Home Run")
				else:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					print(hitlastname, "*Fly Out")
					outs += 1
				diamondcheck = False
			elif diamondx < (diamond + 8) and diamondx > diamond:
				if random.randint(1,20) < 11:
					outs = single(bat, pitch, basepath, True, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(hitlastname, "*Single")
				else:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					print(hitlastname, "*Lineout")
					outs += 1
				diamondcheck = False
				
		
			if diamondcheck:
				if x > 0 and x <= scope[0]:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					box_score(bat, pitch, basepath, "K", "pitcher")
					print(hitlastname, "Strikeout")
					outs += 1
				elif x > scope[0] and x <= scope[1]:
					box_score(bat, pitch, basepath, "BB", "hitter")
					box_score(bat, pitch, basepath, "BB", "pitcher")
					walkhbp(bat, pitch, basepath, score, inning)
					tiredhits += 1
					print(hitlastname, "Walk")
				elif x > scope[1] and x <= scope[2]:
					outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(hitlastname, "Single")
				elif x > scope[2] and x <= scope[3]:
					homerun(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "HR", "hitter")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					box_score(bat, pitch, basepath, "HR", "pitcher")
					tiredhits += 1
					print(hitlastname, "Home Run")
				elif x > scope[3] and x <= scope[4]:
					if tiredroll <= 11:
						outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
						box_score(bat, pitch, basepath, "AB", "hitter")
						box_score(bat, pitch, basepath, "H", "hitter")
						box_score(bat, pitch, basepath, "H", "pitcher")
						tiredhits += 1
						print(lastname, "Single - Tired Pitcher")
					else:
						outs = gbA(bat, pitch, basepath, score, inning, outs, infielddefense)
						box_score(bat, pitch, basepath, "AB", "hitter")
						box_score(bat, pitch, basepath, "IP", "pitcher")
						print(hitlastname, "GroundoutA")
				elif x > scope[4] and x <= scope[5]:
					outs = double(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(hitlastname, "Double")
				elif x > scope[5] and x <= scope[6]:
					triple(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(hitlastname, "Triple")
				elif x > scope[6] and x <= scope[7]:
					outs, catchflag = xchart(bat, pitch, basepath, score, inning, outs, batside, currentdefense, infielddefense)
					print(f"CatchFlag = {catchflag}")
					if catchflag == True:
						box_score(bat, pitch, basepath, "AB", "hitter")
						box_score(bat, pitch, basepath, "IP", "pitcher")
					print(hitlastname, "Defense X Chart")
				else:
					x = random.randint(1, 1000)
					if x >= 333:
						if tiredroll <= 11:
							outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "H", "hitter")
							box_score(bat, pitch, basepath, "H", "pitcher")
							tiredhits += 1
							print(lastname, "Single - Tired Pitcher")
						else:
							outs = gbC(bat, pitch, basepath, score, inning, outs, infielddefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "IP", "pitcher")
							print(lastname, "GroundoutC")
					else:
						if tiredroll <= 11:
							outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "H", "hitter")
							box_score(bat, pitch, basepath, "H", "pitcher")
							tiredhits += 1
							print(lastname, "Single - Tired Pitcher")
						else:
							outs = gbB(bat, pitch, basepath, score, inning, outs, infielddefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "IP", "pitcher")
							print(lastname, "GroundoutB")
		
			#print(lookup(pitch["ID"], "P"))
		
		# HITTER CARD
		else:
			plusroll = random.randint(1,108)
			#hitterrolls += 1
			#rollresult = "H" + str(x)
			#hitterrollslist.append(rollresult)
			batside = bat['Bats']
			if batside == "S":
				if pitch['Throws'] == "R":
					batside = "L"
				else:
					batside = "R"
			if batside == "R":
				if (bat['s_bpvrhp'] == "w"):
					diamond = -1
				else:
					diamond = int(bat['s_bpvrhp'])
				k = bat['s_sovrhp']
				bb = bat['s_bbvrhp']
				hr = bat['s_hrvrhp']
				hbp = bat['s_obvrhp'] - (bat['s_hitvrhp'] + bat['s_bbvrhp'])
				si = bat['s_sivrhp']
				do = bat['s_dovrhp']
				tr = bat['s_trvrhp']
				gidp = bat['s_dpvrhp']
			else:
				if (bat['s_bpvlhp'] == "w"):
					diamond = -1
				else:
					diamond = int(bat['s_bpvlhp'])
				k = bat['s_sovlhp']
				bb = bat['s_bbvlhp']
				hr = bat['s_hrvlhp']
				hbp = bat['s_obvlhp'] - (bat['s_hitvlhp'] + bat['s_bbvlhp'])
				si = bat['s_sivlhp']
				do = bat['s_dovlhp']
				tr = bat['s_trvlhp']
				gidp = bat['s_dpvlhp']
		
			lastname = bat['LastName']
			id = bat['ID']
		
			scope = [k, 
			(k + bb), 
			(k + bb + si),
			(k + bb + si + hbp), 
			(k + bb + si + hbp + hr),
			(k + bb + si + hbp + hr + gidp),
			(k + bb + si + hbp + hr + gidp + do),
			(k + bb + si + hbp + hr + gidp + do + tr)
			]

			#debuglist = [(k + bb), (k + bb + si), (k + bb + si + hbp), (k + bb + si + hbp + hr), (k + bb + si + hbp + hr + gidp), (k + bb + si + hbp + hr + gidp + do), (k + bb + si + hbp + hr + gidp + do + tr)]

			
			diamondx = random.randint(1, 108)
			diamondcheck = True
			if diamondx <= diamond:
				if random.randint(1,20) < 11:
					homerun(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "HR", "hitter")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					box_score(bat, pitch, basepath, "HR", "pitcher")
					tiredhits += 1
					print(lastname, "*Home Run")
				else:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					print(lastname, "*Fly Out")
					outs += 1
				diamondcheck = False
			elif diamondx < (diamond + 8) and diamondx > diamond:
				if random.randint(1,20) < 11:
					outs = single(bat, pitch, basepath, True, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(lastname, "*Single")
				else:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					print(lastname, "*Groundout")
					outs += 1
				diamondcheck = False
		
			if diamondcheck:
				if x > 0 and x <= scope[0]:
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "IP", "pitcher")
					box_score(bat, pitch, basepath, "K", "pitcher")
					print(lastname, "Strikeout")
					outs += 1
				elif x > scope[0] and x <= scope[1]:
					walkhbp(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "BB", "hitter")
					box_score(bat, pitch, basepath, "BB", "pitcher")
					tiredhits += 1
					print(lastname, "Walk")
				elif x > scope[1] and x <= scope[2]:
					outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(lastname, "Single")
				elif x > scope[2] and x <= scope[3]:
					walkhbp(bat, pitch, basepath, score, inning)
					tiredhits += 1
					print(lastname, "Hit by Pitch")
				elif x > scope[3] and x <= scope[4]:
					homerun(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "HR", "hitter")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					box_score(bat, pitch, basepath, "HR", "pitcher")
					tiredhits += 1
					print(lastname, "Home Run")
				elif x > scope[4] and x <= scope[5]:
					if plusroll <= 6 and (hold or infielddefense > 0):
						outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
						box_score(bat, pitch, basepath, "AB", "hitter")
						box_score(bat, pitch, basepath, "H", "hitter")
						box_score(bat, pitch, basepath, "H", "pitcher")
						tiredhits += 1
						print(lastname, "Single on +")
					else:
						outs = gbA(bat, pitch, basepath, score, inning, outs, infielddefense)
						box_score(bat, pitch, basepath, "AB", "hitter")
						box_score(bat, pitch, basepath, "IP", "pitcher")
						print(lastname, "GroundoutA")
				elif x > scope[5] and x <= scope[6]:
					outs = double(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(lastname, "Double")
				elif x > scope[6] and x <= scope[7]:
					triple(bat, pitch, basepath, score, inning)
					box_score(bat, pitch, basepath, "AB", "hitter")
					box_score(bat, pitch, basepath, "H", "hitter")
					box_score(bat, pitch, basepath, "H", "pitcher")
					tiredhits += 1
					print(lastname, "Triple")
				else:
					x = random.randint(1, 1000)
					if x <= 333:
						if plusroll <= 6 and (hold or infielddefense > 0):
							outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "H", "hitter")
							box_score(bat, pitch, basepath, "H", "pitcher")
							tiredhits += 1
							print(lastname, "Single on +")
						else:
							outs = gbC(bat, pitch, basepath, score, inning, outs, infielddefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "IP", "pitcher")
							print(lastname, "GroundoutC")
					else:
						if plusroll <= 6 and (hold or infielddefense > 0):
							outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "H", "hitter")
							box_score(bat, pitch, basepath, "H", "pitcher")
							tiredhits += 1
							print(lastname, "Single on +")
						else:
							outs = gbB(bat, pitch, basepath, score, inning, outs, infielddefense)
							box_score(bat, pitch, basepath, "AB", "hitter")
							box_score(bat, pitch, basepath, "IP", "pitcher")
							print(lastname, "GroundoutB")

		if catchflag == True:
			nocatch = False

	return outs
			
		#print(lookup(bat['ID'], 'H'))

def single(bat, pitch, basepath, onetick, score, inning, outs, batside, currentdefense):
	x = random.randint(1, 1000)
	#Single*
	if x <= 333 or onetick:
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		if basepath[1] > 0:
			basepath[2] = basepath[1]
			basepath[1] = 0
		if basepath[0] > 0:
			basepath[1] = basepath[0]
			basepath[0] = 0
		basepath[0] = bat["ID"]
	#Single**
	elif x > 333 and x <= 667:
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		if basepath[1] > 0:
			runscored(basepath[1], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[1] = 0
		if basepath[0] > 0:
			basepath[2] = basepath[0]
		basepath[0] = bat["ID"]
	#Open Single
	else:
		armroll = random.randint(1,5)
		if batside == "L":
			if armroll == 1:
				for y in currentdefense:
					if y['Position'] == "lf":
						arm = int(y['Arm'])
			elif armroll == 2 or armroll == 3:
				for y in currentdefense:
					if y['Position'] == "cf":
						arm = int(y['Arm'])
			else:
				for y in currentdefense:
					if y['Position'] == "rf":
						arm = int(y['Arm'])
		else:
			if armroll == 1:
				for y in currentdefense:
					if y['Position'] == "rf":
						arm = int(y['Arm'])
			elif armroll == 2 or armroll == 3:
				for y in currentdefense:
					if y['Position'] == "cf":
						arm = int(y['Arm'])
			else:
				for y in currentdefense:
					if y['Position'] == "lf":
						arm = int(y['Arm'])
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		if basepath[1] > 0:
			runnerspeed = lookup(basepath[1], "H", "s_spd")
			if outs == 2:
				toscore = runnerspeed - arm - 2
			else:
				toscore = runnerspeed - arm
			if toscore >= 10:
				if random.randint(1,20) <= toscore:
					runscored(basepath[1], score, inning)
					box_score(bat, pitch, basepath, "R", "pitcher")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					basepath[1] = 0
				else:
					outs += 1
					basepath[1] = 0
			else:
				basepath[2] = basepath[1]
				basepath[1] = 0
		if basepath[0] > 0:
			print("To Code...")
			# Code - Open Single to advance
			# basepath[1] = basepath[0]
			# basepath[0] = 0
		basepath[0] = bat["ID"]

	return outs

def double(bat, pitch, basepath, three, score, inning, outs, batside, currentdefense):
	x = random.randint(1, 1000)
	# If the rare three tick Double (Defense) is hit
	if three:
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
		if basepath[1] > 0:
			runscored(basepath[1], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
		if basepath[0] > 0:
			runscored(basepath[0], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
		basepath[0] = 0
		basepath[1] = bat["ID"]
	#Double**
	elif x <= 500:
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		if basepath[1] > 0:
			runscored(basepath[1], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[1] = 0
		if basepath[0] > 0:
			basepath[2] = basepath[0]
		basepath[0] = 0
		basepath[1] = bat["ID"]
	#Open Double
	else:
		armroll = random.randint(1,5)
		if batside == "L":
			if armroll == 1:
				for y in currentdefense:
					if y['Position'] == "lf":
						arm = int(y['Arm'])
			elif armroll == 2 or armroll == 3:
				for y in currentdefense:
					if y['Position'] == "cf":
						arm = int(y['Arm'])
			else:
				for y in currentdefense:
					if y['Position'] == "rf":
						arm = int(y['Arm'])
		else:
			if armroll == 1:
				for y in currentdefense:
					if y['Position'] == "rf":
						arm = int(y['Arm'])
			elif armroll == 2 or armroll == 3:
				for y in currentdefense:
					if y['Position'] == "cf":
						arm = int(y['Arm'])
			else:
				for y in currentdefense:
					if y['Position'] == "lf":
						arm = int(y['Arm'])
		if basepath[2] > 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		if basepath[1] > 0:
			runscored(basepath[1], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[1] = 0
		if basepath[0] > 0:
			runnerspeed = lookup(basepath[0], "H", "s_spd")
			if outs == 2:
				toscore = runnerspeed - arm - 2
			else:
				toscore = runnerspeed - arm
			if toscore >= 10:
				if random.randint(1,20) <= toscore:
					runscored(basepath[1], score, inning)
					box_score(bat, pitch, basepath, "R", "pitcher")
					box_score(bat, pitch, basepath, "RBI", "hitter")
					basepath[0] = 0
				else:
					outs += 1
					basepath[0] = 0
			else:
				basepath[2] = basepath[0]
				basepath[0] = 0
		basepath[0] = 0
		basepath[1] = bat["ID"]

	return outs

def triple(bat, pitch, basepath, score, inning):
	if basepath[2] > 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	if basepath[1] > 0:
		runscored(basepath[1], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	if basepath[0] > 0:
		runscored(basepath[0], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	basepath[1] = 0
	basepath[0] = 0
	basepath[2] = bat["ID"]

def homerun(bat, pitch, basepath, score, inning):
	if basepath[2] > 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	if basepath[1] > 0:
		runscored(basepath[1], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	if basepath[0] > 0:
		runscored(basepath[0], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
	runscored(bat['ID'], score, inning)
	basepath = [0,0,0]

def walkhbp(bat, pitch, basepath, score, inning):
	if basepath[2] > 0 and basepath[1] > 0 and basepath[0] > 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		box_score(bat, pitch, basepath, "RBI", "hitter")
		basepath[2] = basepath[1]
		basepath[1] = basepath[0]
		basepath[0] = bat["ID"]
	elif basepath[2] >= 0 and basepath[1] == 0 and basepath[0] > 0:
		basepath[1] = basepath[0]
		basepath[0] = bat["ID"]
	elif basepath[2] > 0 and basepath[1] >= 0 and basepath[0] == 0:
		basepath[0] = bat["ID"]
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] > 0:
		basepath[2] = basepath[1]
		basepath[1] = basepath[0]
		basepath[0] = bat["ID"]
	elif basepath[2] == 0 and basepath[1] == 0 and basepath[0] > 0:
		basepath[1] = basepath[0]
		basepath[0] = bat["ID"]
	else:
		basepath[0] = bat['ID']

def stealing(outs, currentdefense, hold):
	#Stealing
	if basepath[0] > 0 and basepath[1] == 0:
		for y in currentdefense:
			if y['Position'] in "p":
				pitchnum = int(y['Arm'])
			if y['Position'] in "c":
				catchnum = int(y['Arm'])
		pitchcatch = pitchnum + catchnum
		steal = lookup(basepath[0], "H", "s_stealing")
		runnerlastname = lookup(basepath[0], "H", "LastName")
		if "*" in steal:
			stealary = steal.split("/")
			firstnum = stealary[0]
			firstnum = firstnum.replace("*","")
			secondary = stealary[1].split(" ")
			secondnum = secondary[0]
			secondnum = secondnum.replace("-","0")

			paramsplitary = steal.split("(")
			paramsplit = paramsplitary[1].split("-")
			paramfirst = paramsplit[0]
			paramsecond = paramsplit[1].replace(")","")

			dicenumbers = []
			for part in firstnum.split(","):
			    if "-" in part:
			        start, end = part.split("-")
			       	dicenumbers.extend(range(int(start), int(end) + 1))
			    else:
			        dicenumbers.append(int(part))
			#print(dicenumbers)

			if hold:
				tostealfirst = int(paramfirst) - int(pitchcatch) - 2
				tostealsecond = int(paramsecond) - int(pitchcatch) - 4
			else:
				tostealfirst = int(paramfirst) - int(pitchcatch)
				tostealsecond = int(paramsecond) - int(pitchcatch)


			if tostealfirst >= 14 or tostealsecond >=14:
				dtwenty = random.randint(1, 20)
				print(f"D20:{dtwenty} - StealNum:{tostealfirst}")
				if dtwenty <= tostealfirst:
					basepath[1] = basepath[0]
					basepath[0] = 0
					print("Stole Second Base")
					#print(lookup(basepath[0],"H", "LastName"), lookup(basepath[1],"H", "LastName"), lookup(basepath[2],"H", "LastName"))
				else:
					basepath[0] = 0
					outs += 1
					print("Caught Stealing Second Base")
					#print(lookup(basepath[0],"H", "LastName"), lookup(basepath[1],"H", "LastName"), lookup(basepath[2],"H", "LastName"))

	elif basepath[1] > 0 and basepath[2] == 0 and random.randint(1, 100) <= 20:
		for y in currentdefense:
			if y['Position'] in "p":
				pitchnum = int(y['Arm'])
			if y['Position'] in "c":
				catchnum = int(y['Arm'])
		pitchcatch = pitchnum + catchnum
		steal = lookup(basepath[1], "H", "s_stealing")
		runnerlastname = lookup(basepath[1], "H", "LastName")
		if "*" in steal:
			stealary = steal.split("/")
			firstnum = stealary[0]
			firstnum = firstnum.replace("*","")
			secondary = stealary[1].split(" ")
			secondnum = secondary[0]
			secondnum = secondnum.replace("-","0")

			paramsplitary = steal.split("(")
			paramsplit = paramsplitary[1].split("-")
			paramfirst = paramsplit[0]
			paramsecond = paramsplit[1].replace(")","")

			dicenumbers = []
			for part in firstnum.split(","):
				if "-" in part:
					start, end = part.split("-")
					dicenumbers.extend(range(int(start), int(end) + 1))
				else:
					dicenumbers.append(int(part))
			#print(dicenumbers)

			if hold:
				tostealsecond = int(paramsecond) - int(pitchcatch) - 4
			else:
				tostealsecond = int(paramsecond) - int(pitchcatch)

			if tostealsecond >= 14:
				dtwenty = random.randint(1, 20)
				print(f"D20:{dtwenty} - StealNum:{tostealsecond}")
				if dtwenty <= tostealsecond:
					basepath[2] = basepath[1]
					basepath[1] = 0
					print("Stole Third Base")
					#print(lookup(basepath[0],"H", "LastName"), lookup(basepath[1],"H", "LastName"), lookup(basepath[2],"H", "LastName"))
				else:
					basepath[1] = 0
					outs += 1
					print("Caught Stealing Third Base")
					#print(lookup(basepath[0],"H", "LastName"), lookup(basepath[1],"H", "LastName"), lookup(basepath[2],"H", "LastName"))
	return outs

def gbC(bat, pitch, basepath, score, inning, outs, infielddefense):
	#Results
	#0 - Infield Back
	#1 - Infield In
	#2 - Corners In
	cornerd = random.randint(1,10)
	#1-5 = 2b/ss
	#6-10 = 3b/1b/p/c
	if basepath[2] > 0 and basepath[1] > 0 and basepath[0] > 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = basepath[1]
			basepath[1] = basepath[0]
			basepath[0] = 0
		elif infielddefense == 1:
			basepath[2] = basepath[1]
			basepath[1] = basepath[0]
			basepath[0] = bat["ID"]
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = basepath[1]
				basepath[1] = basepath[0]
				basepath[0] = 0
			else:
				basepath[2] = basepath[1]
				basepath[1] = basepath[0]
				basepath[0] = bat["ID"]
	elif basepath[2] > 0 and basepath[1] == 0 and basepath[0] > 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[1] = basepath[0]
			basepath[0] = 0
		elif infielddefense == 1:
			basepath[1] = basepath[0]
			basepath[0] = 0
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[1] = basepath[0]
				basepath[0] = 0
			else:
				basepath[1] = basepath[0]
				basepath[0] = 0
	elif basepath[2] > 0 and basepath[1] > 0 and basepath[0] == 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = basepath[1]
			basepath[1] = 0
		elif infielddefense == 1:
			basepath[0] = 0
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = basepath[1]
				basepath[1] = 0
			else:
				basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] > 0:
		basepath[2] = basepath[1]
		basepath[1] = basepath[0]
		basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] == 0:
		basepath[2] = basepath[1]
		basepath[1] = 0
		basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] == 0 and basepath[0] > 0:
		basepath[1] = basepath[0]
		basepath[0] = 0
	else:
		basepath[0] = 0
	outs += 1

	return outs

def gbB(bat, pitch, basepath, score, inning, outs, infielddefense):
	#Results
	#0 - Infield Back
	#1 - Infield In
	#2 - Corners In
	cornerd = random.randint(1,10)
	#1-5 = 2b/ss
	#6-10 = 3b/1b/p/c
	if basepath[2] > 0 and basepath[1] > 0 and basepath[0] > 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = basepath[1]
			basepath[1] = 0
			basepath[0] = bat["ID"]
		elif infielddefense == 1:
			basepath[2] = basepath[1]
			basepath[1] = basepath[0]
			basepath[0] = bat["ID"]
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = basepath[1]
				basepath[1] = 0
				basepath[0] = bat["ID"]
			else:
				basepath[2] = basepath[1]
				basepath[1] = basepath[0]
				basepath[0] = bat["ID"]
	elif basepath[2] > 0 and basepath[1] == 0 and basepath[0] > 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
			basepath[0] = bat["ID"]
		elif infielddefense == 1:
			basepath[2] = 0
			basepath[1] = basepath[0]
			basepath[0] = bat["ID"]
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = 0
				basepath[0] = bat["ID"]
			else:
				basepath[2] = 0
				basepath[1] = basepath[0]
				basepath[0] = bat["ID"]
	elif basepath[2] > 0 and basepath[1] > 0 and basepath[0] == 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = basepath[1]
			basepath[1] = 0
			basepath[0] = bat["ID"]
		elif infielddefense == 1:
			basepath[2] = basepath[1]
			basepath[1] = 0
			basepath[0] = bat["ID"]
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = basepath[1]
				basepath[1] = 0
				basepath[0] = bat["ID"]
			else:
				basepath[2] = basepath[1]
				basepath[1] = 0
				basepath[0] = bat["ID"]
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] > 0:
		basepath[2] = basepath[1]
		basepath[1] = 0
		basepath[0] = bat["ID"]
	elif basepath[2] == 0 and basepath[1] == 0 and basepath[0] > 0:
		basepath[1] = 0
		basepath[0] = bat["ID"]
	else:
		basepath[0] = 0

	outs += 1

	return outs

def gbA(bat, pitch, basepath, score, inning, outs, infielddefense):
	#Results
	#0 - Infield Back
	#1 - Infield In
	#2 - Corners In
	cornerd = random.randint(1,10)
	#1-5 = 2b/ss
	#6-10 = 3b/1b/p/c
	dp = False
	if basepath[2] > 0 and basepath[1] > 0 and basepath[0] > 0:
		if outs == 0 and infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = basepath[1]
			basepath[1] = 0
			basepath[0] = 0
			dp = True
		elif infielddefense == 1:
			basepath[2] = basepath[1]
			basepath[1] = basepath[0]
			basepath[0] = bat["ID"]
			dp = False
		elif infielddefense == 2:
			if cornerd <= 5 and outs == 0:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = basepath[1]
				basepath[1] = 0
				basepath[0] = 0
				dp = True
			elif cornerd > 5 and outs == 0:
				basepath[2] = basepath[1]
				basepath[1] = basepath[0]
				basepath[0] = bat["ID"]
				dp = False
			else:
				outs = 3
		else:
			outs = 3
	elif basepath[2] > 0 and basepath[1] == 0 and basepath[0] > 0:
		if outs == 0 and infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
			basepath[1] = 0
			basepath[0] = 0
			dp = True
		elif infielddefense == 1:
			basepath[2] = 0
			basepath[1] = basepath[0]
			basepath[0] = bat["ID"]
			dp = False
		elif infielddefense == 2:
			if cornerd <= 5 and outs == 0:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = 0
				basepath[1] = 0
				basepath[0] = 0
				dp = True
			elif cornerd > 5 and outs == 0:
				basepath[2] = basepath[1]
				basepath[1] = basepath[0]
				basepath[0] = bat["ID"]
				dp = False
			else:
				outs = 3
		else:
			outs = 3
	elif basepath[2] > 0 and basepath[1] > 0 and basepath[0] == 0:
		if infielddefense == 0:
			runscored(basepath[2], score, inning)
			box_score(bat, pitch, basepath, "R", "pitcher")
			box_score(bat, pitch, basepath, "RBI", "hitter")
			basepath[2] = 0
		elif infielddefense == 1:
			basepath[0] = 0
		else:
			if cornerd <= 5:
				runscored(basepath[2], score, inning)
				box_score(bat, pitch, basepath, "R", "pitcher")
				box_score(bat, pitch, basepath, "RBI", "hitter")
				basepath[2] = 0
			else:
				basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] > 0:
		if outs == 0:
			basepath[2] = basepath[1]
			basepath[1] = 0
			basepath[0] = 0
			dp = True
	elif basepath[2] == 0 and basepath[1] == 0 and basepath[0] > 0:
		if outs == 0:
			basepath[1] = 0
			basepath[0] = 0
			dp = True
	else:
		basepath[0] = 0

	if dp:
		outs += 2
	else:
		outs += 1

	if outs > 3:
		outs = 3

	return outs

def pbwp(bat, pitch, basepath, score, inning, outs):
	if basepath[2] > 0 and basepath[1] > 0 and basepath[0] > 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		basepath[2] = basepath[1]
		basepath[1] = basepath[0]
		basepath[0] = 0
	elif basepath[2] > 0 and basepath[1] == 0 and basepath[0] > 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		basepath[1] = basepath[0]
		basepath[0] = 0
	elif basepath[2] > 0 and basepath[1] > 0 and basepath[0] == 0:
		runscored(basepath[2], score, inning)
		box_score(bat, pitch, basepath, "R", "pitcher")
		basepath[2] = basepath[1]
		basepath[1] = 0
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] > 0:
		basepath[2] = basepath[1]
		basepath[1] = basepath[0]
		basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] > 0 and basepath[0] == 0:
		basepath[2] = basepath[1]
		basepath[1] = 0
		basepath[0] = 0
	elif basepath[2] == 0 and basepath[1] == 0 and basepath[0] > 0:
		basepath[1] = basepath[0]
		basepath[0] = 0
	else:
		basepath[0] = 0

	return outs

def xchart(bat, pitch, basepath, score, inning, outs, batside, currentdefense, infielddefense):
	global tiredhits

	catchflag = True
	#positionshort = bat['Postion'].lower()
	x = random.randint(1, 30)
	rangerating = str(random.randint(1,5))
	eratingrat = str(random.randint(8,30))
	debug =" "

	rangeratingroll = str(random.randint(1,20))
	eratingroll = str(random.randint(1,6) + random.randint(1,6))
	if x <= 3:
		for player in currentdefense:
		    if player["Position"] == "c":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		#result = defenseratingjson[bat['Position']][range_rating][roll]
		#result = eratingjson[bat['Position']][f"e{erating}"][str(roll)]
		result = defenseratingjson["c"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["c"][eratingrat][eratingroll]

		if result == "pb":
			label = "Pass Ball"
		elif result == "wp":
			label = "Wild Pitch"
		elif result == "fo":
			label = "Foul Out"
		else:
			label = result

		print(f"Catcher X - {lastname} - {label}")
	elif x == 4:
		for player in currentdefense:
		    if player["Position"] == "1b":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["1b"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["1b"][eratingrat][eratingroll]
		print(f"First Base X - {lastname} - {result}")
	elif x > 4 and x < 12:
		for player in currentdefense:
		    if player["Position"] == "2b":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["2b"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["2b"][eratingrat][eratingroll]
		print(f"Second Base X - {lastname} - {result}")
	elif x > 11 and x < 20:
		for player in currentdefense:
		    if player["Position"] == "ss":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["ss"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["ss"][eratingrat][eratingroll]
		print(f"Shortstop X - {lastname} - {result}")
	elif x > 19 and x < 22:
		for player in currentdefense:
		    if player["Position"] == "3b":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["3b"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["3b"][eratingrat][eratingroll]
		print(f"Third Base X - {lastname} - {result}")
	elif x > 21 and x < 24:
		for player in currentdefense:
		    if player["Position"] == "lf":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["lf"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["lf"][eratingrat][eratingroll]
		print(f"Left Field X - {lastname} - {result}")
	elif x > 23 and x < 27:
		for player in currentdefense:
		    if player["Position"] == "cf":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["cf"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["cf"][eratingrat][eratingroll]
		print(f"Center Field X - {lastname} - {result}")
	elif x > 26 and x < 29:
		for player in currentdefense:
		    if player["Position"] == "rf":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["rf"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["rf"][eratingrat][eratingroll]
		print(f"Right Field X - {lastname} - {result}")
	else:
		for player in currentdefense:
		    if player["Position"] == "p":
		        rangerating = str(player["Range"])
		        eratingrat = str(player["ERating"])
		        lastname = player['LastName']
		        break
		result = defenseratingjson["p"][rangerating][rangeratingroll]
		if result == "e":
			result = eratingjson["p"][eratingrat][eratingroll]
		print(f"Pitcher X - {lastname} - {result}")



	if "SI" in result:
		if result.count("*") == 1:
			outs = single(bat, pitch, basepath, True, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			box_score(bat, pitch, basepath, "H", "hitter")
			tiredhits += 1
		else:
			outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			box_score(bat, pitch, basepath, "H", "hitter")
			tiredhits += 1
	elif "DO" in result:
		if result.count("*") == 3:
			outs = double(bat, pitch, basepath, True, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			box_score(bat, pitch, basepath, "H", "hitter")
			tiredhits += 1
		else:
			outs = double(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			box_score(bat, pitch, basepath, "H", "hitter")
			tiredhits += 1
	elif "TR" in result:
		triple(bat, pitch, basepath, score, inning)
		box_score(bat, pitch, basepath, "AB", "hitter")
		box_score(bat, pitch, basepath, "H", "hitter")
		tiredhits += 1
	elif "e" in result:
		print("Error Check")
		if result[1:2] == "1":
			outs = single(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			tiredhits += 1
		elif result[1:2] == "2":
			outs = double(bat, pitch, basepath, False, score, inning, outs, batside, currentdefense)
			box_score(bat, pitch, basepath, "AB", "hitter")
			tiredhits += 1
		else:
			triple(bat, pitch, basepath, score, inning)
			box_score(bat, pitch, basepath, "AB", "hitter")
	elif "gbA" in result:
		outs = gbA(bat, pitch, basepath, score, inning, outs, infielddefense)
		box_score(bat, pitch, basepath, "AB", "hitter")
		box_score(bat, pitch, basepath, "IP", "pitcher")
	elif "gbB" in result:
		outs = gbB(bat, pitch, basepath, score, inning, outs, infielddefense)
		box_score(bat, pitch, basepath, "AB", "hitter")
		box_score(bat, pitch, basepath, "IP", "pitcher")
	elif "gbC" in result:
		outs = gbC(bat, pitch, basepath, score, inning, outs, infielddefense)
		box_score(bat, pitch, basepath, "AB", "hitter")
		box_score(bat, pitch, basepath, "IP", "pitcher")
	elif ("pb" in result) or ("wp" in result):
		outs = pbwp(bat, pitch, basepath, score, inning, outs) 
		catchflag = False
	elif "fo" in result:
		box_score(bat, pitch, basepath, "AB", "hitter")
		box_score(bat, pitch, basepath, "IP", "pitcher")
		outs += 1
	else:
		print("X Rating - Out")

	return outs, catchflag

def runscored(runner, score, inning):	
	print("*** RUN SCORED ***")
	trueinning = inning - 1
	score[trueinning] = score[trueinning] + 1
	box_score(runner,"0","0","R","hitter")

def endurancecheck(endurance):
	inningary = endurance.split("S(")
	if "*" in inningary[1]:
		secondnum = inningary[1].split("*)")
	else:
		secondnum = inningary[1].split(")") 
	return int(secondnum[0])	

def box_score(bat, pitch, basepath, category, type):
	if type == "hitter":
		# Look at runscored().  "R" is only for scoring runs.  'runner' is passed as the ID.  So 'runner' is actually bat here.
		if category == "R":
			for x in home_hitting_box:
				if x['ID'] == bat:
					x[category] += 1
					print(f"{x['FirstName']} {x['LastName']} - {category}: {x[category]}")
					return

			for y in away_hitting_box:
				if y['ID'] == bat:
					y[category] += 1
					print(f"{y['FirstName']} {y['LastName']} - {category}: {y[category]}")
					return

		else:	
			for x in home_hitting_box:
				if x['ID'] == bat['ID']:
					x[category] += 1
					print(f"{x['FirstName']} {x['LastName']} - {category}: {x[category]}")
					return

			for y in away_hitting_box:
				if y['ID'] == bat['ID']:
					y[category] += 1
					print(f"{y['FirstName']} {y['LastName']} - {category}: {y[category]}")
					return
	else:
		for x in home_pitching_box:
			if x['ID'] == pitch['ID']:
				x[category] += 1
				print(f"{x['FirstName']} {x['LastName']} - {category}: {x[category]}")
				return

		for y in away_pitching_box:
			if y['ID'] == pitch['ID']:
				y[category] += 1
				print(f"{y['FirstName']} {y['LastName']} - {category}: {y[category]}")
				return

def holdchoice(pitch, basepath, score, oppscore, inning, outs, currentdefense):
	for y in currentdefense:
		if y['Position'] in "p":
			pitchnum = int(y['Arm'])
		if y['Position'] in "c":
			catchnum = int(y['Arm'])
	pitchcatch = pitchnum + catchnum
	steal = lookup(basepath[0], "H", "s_stealing")

	#tostealfirst = int(paramfirst) - int(pitchcatch) - 2
	#tostealsecond = int(paramsecond) - int(pitchcatch) - 4

	if basepath[0] > 0 and basepath[1] == 0:
		steal = lookup(basepath[0], "H", "s_stealing")
		if "*" in steal:
			stealary = steal.split("/")
			firstnum = stealary[0]
			firstnum = firstnum.replace("*","")

			paramsplitary = steal.split("(")
			paramsplit = paramsplitary[1].split("-")
			paramfirst = paramsplit[0]
			paramsecond = paramsplit[1].replace(")","")

			tostealfirst = int(paramfirst) - int(pitchcatch) - 2

			if tostealfirst > 13 and (inning != 9 and (sum(score) - sum(oppscore) > 1)):
				return True
			else:
				return False

	elif basepath[1] > 0 and basepath[2] == 0:
		steal = lookup(basepath[1], "H", "s_stealing")

		if "*" in steal:
			stealary = steal.split("/")
			firstnum = stealary[0]
			firstnum = firstnum.replace("*","")

			paramsplitary = steal.split("(")
			paramsplit = paramsplitary[1].split("-")
			paramfirst = paramsplit[0]
			paramsecond = paramsplit[1].replace(")","")

			tostealsecond = int(paramsecond) - int(pitchcatch) - 4

			if tostealsecond > 13 and outs < 2 and (inning != 9 and (sum(score) - sum(oppscore) > 1)):
				return True
			else:
				return False

	else:
		return False

def infielddefensechoice(bat, pitch, basepath, score, oppscore, inning, hold):
	#Results
	#0 - Infield Back
	#1 - Infield In
	#2 - Corners In
	result = 0
	x = random.randint(1,100)
	if basepath[2] > 0 and basepath[1] == 0:
		if (inning > 5 or (x <= 10)) and ((sum(score) - sum(oppscore)) <= 2 or (sum(oppscore) - sum(score)) <= 3):
			if hold:
				return 2
			else:
				return 1
		elif hold and x <= 30:
			return 0
		elif hold and x > 30:
			return 2
		else:
			return 0
	elif basepath[2] > 0 and basepath[1] > 0 and basepath[0] == 0:
		if (inning > 5 or (x <= 10)) and ((sum(score) - sum(oppscore)) <= 2 or (sum(oppscore) - sum(score)) <= 3):
			return 1
		else:
			return 0

	return 0





#print(data[0]['FirstName'] + ' ' + data[0]['LastName'])
#print(data[0]['s_mlbteam'][1])        # Gotham Knights
#print(data[0]['s_war'])
'''
awayb1 = awaydata[0]
awayb2 = awaydata[1]
awayb3 = awaydata[2]
awayb4 = awaydata[3]
awayb5 = awaydata[4]
awayb6 = awaydata[5]
awayb7 = awaydata[6]
awayb8 = awaydata[7]
awayb9 = awaydata[8]

homeb1 = homedata[0]
homeb2 = homedata[1]
homeb3 = homedata[2]
homeb4 = homedata[3]
homeb5 = homedata[4]
homeb6 = homedata[5]
homeb7 = homedata[6]
homeb8 = homedata[7]
homeb9 = homedata[8]
'''

homelineup = []
awaylineup = []
home_hitting_box = []
away_hitting_box = []
home_pitching_box = []
away_pitching_box = []
homebench = []
awaybench = []
homebullpen = []
awaybullpen = []
#pitchrolls = 0
#hitterrolls = 0
#pitchrollslist = []
#hitterrollslist = []

homepitcher = homepitch[0]
awaypitcher = awaypitch[0]
homepitcher['Position'] = "P"
awaypitcher['Position'] = "P"
hometemplate = {"ID": homepitcher['ID'], "FirstName": homepitcher['FirstName'], "LastName": homepitcher['LastName'], "IP": 0, "H": 0, "R": 0, "ER": 0, "HR": 0, "K": 0, "BB": 0}
awaytemplate = {"ID": awaypitcher['ID'], "FirstName": awaypitcher['FirstName'], "LastName": awaypitcher['LastName'], "IP": 0, "H": 0, "R": 0, "ER": 0, "HR": 0, "K": 0, "BB": 0}
home_pitching_box.append(hometemplate)
away_pitching_box.append(awaytemplate)

for x in homedata:
	#posstring = x['s_fielding'].split("-")
	#x['Position'] = posstring[0].upper()
	x['Position'] = ""
	x = extrabases(x)
for x in awaydata:
	#posstring = x['s_fielding'].split("-")
	#x['Position'] = posstring[0].upper()
	x['Position'] = ""
	x = extrabases(x)

#homelineup = getlineup(homedata, homelineup, awaypitcher['FirstName'], awaypitcher['LastName'], awaypitcher['Throws'], awaypitcher['s_bal'])
#awaylineup = getlineup(awaydata, awaylineup, homepitcher['FirstName'], homepitcher['LastName'], homepitcher['Throws'], homepitcher['s_bal'])
homelineup = getlineup_json(homedata, homelineup, awaypitcher['Throws'], awaypitcher['s_bal'])
awaylineup = getlineup_json(awaydata, awaylineup, homepitcher['Throws'], homepitcher['s_bal'])
#homelineup = []
count = 0
while count < 9:
	#homelineup.append(homedata[count])
	#awaylineup.append(awaydata[count])
	hometemplate = {"ID": homelineup[count]['ID'], "FirstName": homelineup[count]['FirstName'], "LastName": homelineup[count]['LastName'], "pinch": 0, "pinchposition": 0, "AB": 0, "H": 0, "R": 0, "RBI": 0, "HR": 0, "2B": 0, "3B": 0, "SB": 0, "CS": 0, "E": 0, "BB": 0, "SO": 0}
	awaytemplate = {"ID": awaylineup[count]['ID'], "FirstName": awaylineup[count]['FirstName'], "LastName": awaylineup[count]['LastName'], "pinch": 0, "pinchposition": 0, "AB": 0, "H": 0, "R": 0, "RBI": 0, "HR": 0, "2B": 0, "3B": 0, "SB": 0, "CS": 0, "E": 0, "BB": 0, "SO": 0}
	home_hitting_box.append(hometemplate)
	away_hitting_box.append(awaytemplate)
	count = count + 1

homebench = getbench(homedata, homelineup, homebench)
awaybench = getbench(awaydata, awaylineup, awaybench)
homebullpen = getbullpen(homepitch, homepitcher, homebullpen)
awaybullpen = getbullpen(awaypitch, awaypitcher, awaybullpen)

#print(homelineup[1])

home_defense = []
away_defense = []

home_defense = setcurrentdefense(home_defense, homelineup, homepitcher)
away_defense = setcurrentdefense(away_defense, homelineup, homepitcher)
'''
home_defense = [{"ID": 38, "FirstName": "Ernie", "LastName": "Banks", "Position": "ss", "Range": 2, "ERating": 19, "Arm": 0},
				{"ID": 47, "FirstName": "Albert", "LastName": "Belle", "Position": "lf", "Range": 3, "ERating": 8, "Arm": 0},
				{"ID": 491, "FirstName": "Ryne", "LastName": "Sandberg", "Position": "2b", "Range": 1, "ERating": 8, "Arm": 0},
				{"ID": 312, "FirstName": "Jason", "LastName": "Kendall", "Position": "c", "Range": 3, "ERating": 3, "Arm": 0},
				{"ID": 482, "FirstName": "Pete", "LastName": "Rose", "Position": "3b", "Range": 3, "ERating": 16, "Arm": 0},
				{"ID": 228, "FirstName": "Juan", "LastName": "Gonzalez", "Position": "rf", "Range": 3, "ERating": 10, "Arm": 0},
				{"ID": 573, "FirstName": "Mo", "LastName": "Vaughn", "Position": "1b", "Range": 4, "ERating": 7, "Arm": 0},
				{"ID": 88, "FirstName": "Brett", "LastName": "Butler", "Position": "cf", "Range": 2, "ERating": 3, "Arm": 0}
				]
#away_defense = []
away_defense = [{"ID": 554, "FirstName": "Jim", "LastName": "Thome", "Position": "1b", "Range": 4, "ERating": 10, "Arm": 0},
				{"ID": 315, "FirstName": "Harmon", "LastName": "Killebrew", "Position": "3b", "Range": 4, "ERating": 26, "Arm": 0},
				{"ID": 506, "FirstName": "Corey", "LastName": "Seager", "Position": "ss", "Range": 3, "ERating": 10, "Arm": 0},
				{"ID": 552, "FirstName": "Mickey", "LastName": "Tettleton", "Position": "c", "Range": 3, "ERating": 1, "Arm": 0},
				{"ID": 117, "FirstName": "Jazz", "LastName": "Chisholm, Jr.", "Position": "2b", "Range": 2, "ERating": 20, "Arm": 0},
				{"ID": 462, "FirstName": "Bryan", "LastName": "Reynolds", "Position": "rf", "Range": 4, "ERating": 2, "Arm": -1},
				{"ID": 158, "FirstName": "Willie", "LastName": "Davis", "Position": "cf", "Range": 2, "ERating": 8, "Arm": -1},
				{"ID": 269, "FirstName": "Bobby", "LastName": "Higginson", "Position": "lf", "Range": 2, "ERating": 9, "Arm": -2}
				]
'''

'''
for x in homelineup:
	#position = "ex"
	posstring = x['s_fielding'].split("-")
	x['Position'] = posstring[0].upper()
	x = extrabases(x)
	#y = (defenseformation(x))
	#home_defense.append({"ID": x['ID'], "FirstName": x['FirstName'], "LastName": x['LastName'], "Position": y[0], "Range": y[1], "ERating": y[2], "Arm": y[3]})
#y = (defenseformation(homepitcher))
#home_defense.append({"ID": homepitcher['ID'], "FirstName": homepitcher['FirstName'], "LastName": homepitcher['LastName'], "Position": y[0], "Range": y[1], "ERating": y[2], "Arm": y[3]})
home_defense.append({"ID": 296, "FirstName": "Satchel", "LastName": "Paige", "Position": "p", "Range": 2, "ERating": 10, "Arm": 0})

for x in awaylineup:
	#position = "ex"
	posstring = x['s_fielding'].split("-")
	x['Position'] = posstring[0].upper()
	x = extrabases(x)
	#y = (defenseformation(x))
	#away_defense.append({"ID": x['ID'], "FirstName": x['FirstName'], "LastName": x['LastName'], "Position": y[0], "Range": y[1], "ERating": y[2], "Arm": y[3]})
#y = (defenseformation(awaypitcher))
#away_defense.append({"ID": awaypitcher['ID'], "FirstName": awaypitcher['FirstName'], "LastName": awaypitcher['LastName'], "Position": y[0], "Range": y[1], "ERating": y[2], "Arm": y[3]})
away_defense.append({"ID": 356, "FirstName": "Babe", "LastName": "Ruth", "Position": "p", "Range": 1, "ERating": 16, "Arm": -3})
'''

for x in homepitch:
	x = extrabases(x)

for x in awaypitch:
	x = extrabases(x)

	

lineupcount = 0
count = 1

while count < 10: 
	print(count, homelineup[lineupcount]['Position'], homelineup[lineupcount]['FirstName'], homelineup[lineupcount]['LastName'], homelineup[lineupcount]['b_batting_avg'], homelineup[lineupcount]['b_hr'], homelineup[lineupcount]['b_rbi'])
	count = count + 1
	lineupcount = lineupcount + 1

print("SP",homepitcher['FirstName'],homepitcher['LastName'])
print("")

lineupcount = 0	
count = 1
while count < 10:
	print(count, awaylineup[lineupcount]['Position'], awaylineup[lineupcount]['FirstName'], awaylineup[lineupcount]['LastName'], awaylineup[lineupcount]['b_batting_avg'], awaylineup[lineupcount]['b_hr'], awaylineup[lineupcount]['b_rbi'])
	count = count + 1
	lineupcount = lineupcount + 1
	
print("SP",awaypitcher['FirstName'],awaypitcher['LastName'])


outs = 0
inning = 1
awaycount = 0
homecount = 0
tiredhits = 0
homescore = [0,0,0,0,0,0,0,0,0]
awayscore = [0,0,0,0,0,0,0,0,0]
current_defense = []
homepitchertired = False
awaypitchertired = False
while inning < 10:

	enduranceinning = endurancecheck(homepitcher['s_endurance'])

	basepath=[0,0,0]
	outs = 0
	print("")
	print("Away at Bat - Top", inning, sum(awayscore), sum(homescore), homepitcher['LastName'])
	print("-----------")
	current_defense = home_defense
	while outs < 3:
		if enduranceinning >= inning and tiredhits >= 3:
			homepitchertired = True
		outs = diceroll(awaylineup[awaycount], homepitcher, awayscore, homescore, inning, outs, current_defense, homepitchertired)
		awaycount = awaycount + 1
		if awaycount == 9:
			awaycount = 0
	tiredhits = 0

	enduranceinning = endurancecheck(awaypitcher['s_endurance'])

	basepath=[0,0,0]
	outs = 0
	print("")
	print("Home at Bat - Bottom", inning, sum(awayscore), sum(homescore), awaypitcher['LastName'])
	print("-----------")
	current_defense = away_defense
	while outs < 3:
		if enduranceinning >= inning and tiredhits >= 3:
			awaypitchertired = True
		outs = diceroll(homelineup[homecount], awaypitcher, homescore, awayscore, inning, outs, current_defense, awaypitchertired)
		homecount = homecount + 1
		if homecount == 9:
			homecount = 0
	tiredhits = 0
			
	inning = inning + 1
			
		
#108 dice chances
print (home_hitting_box)
print (away_hitting_box)


print("")
print("----------------------------------------------------")
print("")
print(f"{'INNING':<2}{'1':>2}{'2':>2}{'3':>2}{'4':>2}{'5':>2}{'6':>2}{'7':>2}{'8':>2}{'9':>2}{'R':>4}")
print(f"{'AWAY':<6}{awayscore[0]:>2}{awayscore[1]:>2}{awayscore[2]:>2}{awayscore[3]:>2}{awayscore[4]:>2}{awayscore[5]:>2}{awayscore[6]:>2}{awayscore[7]:>2}{awayscore[8]:>2}{sum(awayscore):>4}")
print(f"{'HOME':<6}{homescore[0]:>2}{homescore[1]:>2}{homescore[2]:>2}{homescore[3]:>2}{homescore[4]:>2}{homescore[5]:>2}{homescore[6]:>2}{homescore[7]:>2}{homescore[8]:>2}{sum(homescore):>4}")
print("")
print("-----------------    BOX SCORE    ------------------")
print("")
print(f"{'PLAYER':<25}{'AB':>4}{'R':>4}{'H':>4}{'RBI':>5}{'HR':>4}")
for player in away_hitting_box:
    print(f"{player['LastName']:<25}{player['AB']:>4}{player['R']:>4}{player['H']:>4}{player['RBI']:>5}{player['HR']:>4}")

print("")
print("----------------------------------------------------")
print("")
print(f"{'PITCHER':<25}{'IP':>4}{'R':>4}{'H':>4}{'K':>5}{'BB':>4}{'HR':>4}")
for player in away_pitching_box:
	innings = player['IP'] // 3
	remainingouts = player['IP'] % 3
	displayip = f"{innings}.{remainingouts}"
	print(f"{player['LastName']:<25}{displayip:>4}{player['R']:>4}{player['H']:>4}{player['K']:>5}{player['BB']:>4}{player['HR']:>4}")
print(" ")
print(" ")
print(" ")


print(f"{'PLAYER':<25}{'AB':>4}{'R':>4}{'H':>4}{'RBI':>5}{'HR':>4}")
for player in home_hitting_box:
    print(f"{player['LastName']:<25}{player['AB']:>4}{player['R']:>4}{player['H']:>4}{player['RBI']:>5}{player['HR']:>4}")
print("")
print("----------------------------------------------------")
print("")
print(f"{'PITCHER':<25}{'IP':>4}{'R':>4}{'H':>4}{'K':>5}{'BB':>4}{'HR':>4}")
for player in home_pitching_box:
	innings = player['IP'] // 3
	remainingouts = player['IP'] % 3
	displayip = f"{innings}.{remainingouts}"
	print(f"{player['LastName']:<25}{displayip:>4}{player['R']:>4}{player['H']:>4}{player['K']:>5}{player['BB']:>4}{player['HR']:>4}")

'''	
print(" ")
print(" ")

print(f"Pitcher Rolls {pitchrolls}")
print("")
print(pitchrollslist)
print("")
print("-------------------")
print("")
print(f"Hitter Rolls {hitterrolls}")
print("")
print(hitterrollslist)
'''
