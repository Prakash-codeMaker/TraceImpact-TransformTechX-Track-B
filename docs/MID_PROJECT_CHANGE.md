# Mid-project client change note

**Status as of 17 December 2026: awaiting client change message.**

The brief says a short client message will arrive around Day 5 and asks for a half-page note describing the response. No separate Day-5 change message was included in the email thread or challenge attachment available for this implementation. I have not invented a client instruction or represented a hypothetical as an actual requirement.

The design isolates policy decisions from traversal and explanation. When the message arrives, I will:

1. Record the exact new instruction, the affected rule and the reason for the change.
2. Update the policy implementation and add at least one regression test that fails under the old behavior and passes under the new one.
3. Recompute the independent answer key from the revised written rules, then rerun all 15 requests.
4. Compare the before/after affected IDs, explain any changed results and preserve the previous dataset/rule version in the audit history.
5. Add a short reviewer note identifying the change, the test evidence and any uncertainty requiring engineer clarification.

Until the client message is received, the current baseline remains the explicit five-rule interpretation in the supplied brief. This status is a known submission limitation, not a claimed completion of the Day-5 change exercise.
