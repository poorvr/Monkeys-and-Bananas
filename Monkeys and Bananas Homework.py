def bananabid(my_player_number, my_bananas, monkey_position, opponent_bananas, past_bid_list, turn_number):
    # banana_lead_ratio = 0.30
    banana_push = 10
    bid = 0

    #pulling last bids
    my_last = (past_bid_list[-1])[my_player_number - 1]
    opp_last = (past_bid_list[-1])[2 - my_player_number]
    opp_second_to_last = (past_bid_list[-2])[2 - my_player_number]

    #checking for the bidding higher condition
    negative_constant = 1
    if player_number == 1:
        negative_constant == -1
        
    bidding_higher_condition = (my_bananas < 1.3*opponent_bananas) and ((monkey_position == 0) or (monkey_position == negative_constant*1) or (monkey_position == negative_constant*2))
   
    #determining if we won last round 
    we_won_last = (my_last > opp_last)

    """# determiniming which side the monkey is leaning on (returns True if the monkey is on our side)
    if my_player_number == 1:
        monkey_on_our_side = (monkey_position <= 0)  # negative 
    else:
        monkey_on_our_side = (monkey_position >= 0) # positive"""

    #bid 0 on the first turn
    if turn_number == 1:
        return 0
    
    # if our opponent bets 0 continously 
    """
    seen_opp_bet = False
    for (p1, p2) in past_bid_list:
        
        if my_player_number == 1:
            b = p2
        else:
            b = p1
        
        # our opponent has finally bet
        if b > 0:
            seen_opp_bet = True
    if not seen_opp_bet:
        return 0
    """
    if opponent_bananas == 0:
        return 1
    #normal case, +1
    else:
        if (we_won_last == False) and (my_last == 0):
            bid += (opp_last + 1)
    #if we won last round or if opponent has bid 0 (auto bid 0)     
        if we_won_last or opp_last == 0:
            bid += 0
        #if we lost after adding 1
        if (we_won_last == False) and (my_last == opp_second_to_last + 1):
            bid += (opp_last + 0.1(my_bananas))
        # if we lead by enough (by 30% more)
        if bidding_higher_condition:
            """my_bananas >= int(opponent_bananas * (1.0 + banana_lead_ratio)):
            if opp_last is not None:
                bid = (opp_last + banana_push) 
            else:
                bid = banana_push"""
            bid += 0.15(my_bananas)
        if monkey_position == (-2*negative_constant):
            if my_bananas >= opponent_bananas:
                bid += (opponent_bananas + 1)
            else:
                bid += 0.5(my_bananas)

        """# monkey not on our side and we lost last round
        elif not monkey_on_our_side and (opp_last is not None):
            bid = opp_last + banana_push
        
        # normal case, just bid one more than opponent's last
        else:
        if opp_last is not None:
                bid = opp_last + 1
        else:
                bid = 1"""
        
        return bid 