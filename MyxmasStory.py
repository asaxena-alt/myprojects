start = input("Its the day before Christmas, and you have your daily shift at the local supermarket.Tonight you are scheduled from 5:00pm to 9:00pm. Your boss made it clear: attendance is mandatory. As you walk out of the store, you spot your friend Shane clocking out. He calls your name over.'Hey, want to skip and grab some hot cocoa at the cafe next door? Your stomache growls. Shane the grins and says, 'ill take that as a yes?' You then say...(Yes/no):")

if start == "Yes":
    print("You quickly reply, 'Yeah im down lets go!'")
    print("Result : You go get some hot cocoa with Shane and your boss finds out. Your boss then fires you for skipping. Hey... at least it was worth it!")

elif start == "No":
    print("'I wish', you say, letting out a sigh. 'My boss said I have to work late because its mandatory.' Shanes shoulders slump. 'Thats a bummer... maybe next time. Hey, If you need anything, give me a call!' He offers you a quick wave as you head to the counter to clock in.")
    print("Result: As you approach your counter, a surge of coustemers rushes towards you. 'HEY, I WAS FIRST IN LINE!' 'NO I WAS! MOVE OVER!' You cant help but contemplate your life desicions and wonder why you still work here - but hey, a paycheck is a paycheck. You then decide to hear the Karen out. SHe then goes on a 20 minute rant till you say, 'So you are upset that a kid got to the line first before you could because you reserved it in your brain?' The karen yells, 'OMG YES YOU UNDERSTAND! PUNISH THE KID IMEEDIATLEY!'")
    ques2 = input("Are you going to punish the kid? (yes or no)")
    if ques2 == "Yes":
        print("You decided to punish the kid, which leaves the Karen satisified, but the kid furious. Later, you discover that the kid is you boss's son-and your boss promptly fires you. That's one way to lose your job...")
    elif ques2 == "No":
        print("'Ma'am, you are going to have to leave.' you say. She yells, 'NO I DON'T WANT TO!' You reply, 'But you will.' You press the security button, and soon, she's escorted out. As she's leaving, she calls back, 'Let's see what Shane thinks about this!' The mention of Shane catches you off - gaurd. What could her connection be? Still, it's none of your business. You finish your shift, clock out, and head home. As long as you get paid, that's all that matters. Until you get a text from Shane...")