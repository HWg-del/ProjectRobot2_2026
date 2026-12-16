# Product backlog

The K210 identifies enrolled participants. The micro:bit displays a number and plays a melody. A separate Python demonstration checks the integrity of a selected image.

The product owner accepts each story after reviewing its evidence. The estimates below are planning values.

## Sprint 1   Assembly and display

### US01   Robot assembly

Must priority · 3 points · 4 estimated hours

As a developer, I need a stationary car with a working K210 and micro:bit so I can test recognition.

**Acceptance.** Identify the mounted K210 and micro:bit V2, verify power and photograph the assembled car.

### US02   LED output

Must priority · 3 points · 4 estimated hours

As a user, I want to see 1, 2 and 3 on the LED matrix so I can check the display independently.

**Acceptance.** Run the MicroPython display test. Verify each digit on the physical LED matrix.

### US03   Agile and version control

Must priority · 2 points · 4 estimated hours

As a reviewer, I want to trace each role through a retained Git branch.

**Acceptance.** Use the three role branches. Keep the command record, merge the final work into main and retain all branches.

## Sprint 2   Face recognition and feedback

### US04   Enrollment

Must priority · 3 points · 4 estimated hours

As a volunteer, I want to enroll under a number and decide whether my image can be recorded.

**Acceptance.** Obtain consent. Assign 0, 1 and 2 to three volunteers on the K210. Keep private images out of Git.

### US05   Recognition and mapping

Must priority · 5 points · 6 estimated hours

As an enrolled user, I want my ID and a matching melody so I can check the result by sight and sound.

**Acceptance.** Record the LED and sound for 0 with Power Up, 1 with Jump Up and 2 with Jump Down. Repeat a known face.

### US06   Unknown and absent faces

Must priority · 3 points · 4 estimated hours

As a visitor, I want to know when no ID has been recognized so a missing match is clear.

**Acceptance.** Test unregistered and absent faces. Check for incorrect responses and note any stale display. ID 0 is a valid match.

### US07   Serial reliability

Should priority · 2 points · 4 estimated hours

As a developer, I want to read K210 results in Python so I can compare them with MakeCode.

**Acceptance.** Read K210 recognition results over UART in MicroPython. Check known and unknown cases on the actual board.

## Sprint 3   Data protection and evaluation

### US08   Face data protection

Must priority · 3 points · 4 estimated hours

As a participant, I want to verify that changes to a selected face sample can be detected.

**Acceptance.** Hash a permitted face crop with a random salt, verify the original and detect a one-pixel edit. Keep the file private.

### US09   System evaluation

Must priority · 2 points · 3 estimated hours

As a reviewer, I want evidence that separates display tests, recognition and image integrity.

**Acceptance.** Record the actual hardware results and software checks separately. Include failures and test conditions.

### US10   Submission and demonstration

Must priority · 3 points · 5 estimated hours

As an assessor, I need the English reports and a live demonstration to evaluate the work.

**Acceptance.** Use the supplied templates. Check code, Git history, slides and the five-minute video. Verify both report links.
