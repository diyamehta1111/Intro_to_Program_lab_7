intro = """
You arrive in Redwood Hollow — a quiet town filled with dark secrets. An old friend has gone missing, and everyone here seems to know more than they’re saying. With only your instincts and a small notebook, you must uncover the truth.

But be careful…
In this town, trusting the wrong person could make you the next victim.
"""

def detective_game():
    evidence = 0
    suspicion = 0
    
    # Lists for suspects and evidence
    suspects = ["Sarah (wife)", "Marcus (partner)", "Jennifer (secretary)"]
    evidence_found = []
    
    print("Mayor Thomas Hawthorne was murdered. You must find the killer.")
    print("Suspects:")
    for i, suspect in enumerate(suspects, 1):
        print(f"{i}. {suspect}")
    
    print(intro)
    firstChoice = input("Press Enter to start...")
    

    #Scene1
    print("What do you do first?")
    print("1. Check crime scene")
    print("2. Question Sarah")
    print("3. Question Marcus")
    choice = input("Choice (1-3): ")

    if choice == "1":
        evidence += 2
        evidence_found.append("threatening letter")
        evidence_found.append("broken window")
        print("\nYou find a threatening letter and broken window.")
        print(f"[Evidence: {evidence}]")
    elif choice == "2":
        evidence += 1
        evidence_found.append("Sarah's alibi")
        print("\nSarah says she was at a charity gala. She mentions Marcus and Thomas argued about money.")
        print(f"[Evidence: {evidence}]")
    else:
        suspicion += 1
        print("\nMarcus is nervous and has no alibi. He's hiding something.")
        print(f"[Evidence: {evidence}, Suspicion: {suspicion}]")

    input("\nPress Enter...")

    # Scene 2
    print("\nWhat's your next move?")
    print("1. Question Jennifer")
    print("2. Break into Marcus's office")
    print("3. Make an accusation now")
    choice = input("Choice (1-3): ")
    
    if choice == "1":
        evidence += 2
        evidence_found.append("Jennifer's testimony")
        print("\nJennifer reveals Marcus and Thomas had a huge fight. Marcus said 'You're ruining everything!'")
        print(f"[Evidence: {evidence}]")
    elif choice == "2":
        suspicion += 2
        if suspicion >= 3:
            print("\nYou're caught breaking in! Career over.")
            print("ENDING: Arrested")
            return
        evidence += 3
        evidence_found.append("embezzlement records")
        print("\nYou find proof Marcus embezzled $500,000. Thomas was going to report him.")
        print(f"[Evidence: {evidence}]")
    else:
        if evidence < 3:
            print("\nNot enough evidence. You accuse the wrong person. Killer escapes!")
            print("ENDING: Wrong Accusation")
            return
    
    input("\nPress Enter...")

    # Final Choice
    print("\nWho is the killer?")
    print("1. Sarah")
    print("2. Marcus")
    print("3. Jennifer")
    choice = input("Choice (1-3): ")
    
    if choice == "2" and evidence >= 4:
        print("\n✓ CORRECT! Marcus killed Thomas to hide his embezzlement.")
        print("ENDING: Case Solved!")
    elif choice == "2":
        print("\nRight suspect, but not enough evidence. Marcus walks free.")
        print("ENDING: Insufficient Evidence")
    else:
        print("\nWrong! While you arrested the innocent, Marcus fled the country.")
        print("ENDING: Wrong Accusation")
    
    print(f"\nFinal Stats - Evidence: {evidence}, Suspicion: {suspicion}")
    print("Evidence collected:")
    for item in evidence_found:
        print(f"- {item}")

# Run the game
detective_game()