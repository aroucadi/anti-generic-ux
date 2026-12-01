# assets/demo.tape — 18-second Before vs. After Proof
Output assets/demo.gif
Output assets/demo.mp4

Set Shell "bash"
Set FontSize 16
Set Width 1200
Set Height 680
Set Padding 24
Set Theme "Catppuccin Mocha"
Set TypingSpeed 45ms
Set Framerate 30

# Beat 1: Audit an AI-generated frontend for generic slop (Before)
Type "# 1. Scan frontend code for purple gradients, fake buttons, and missing focus rings"
Enter
Sleep 600ms
Type "python3 scripts/audit_ui_slop.py ./src --format table"
Enter
Sleep 3500ms

# Beat 2: Verify clean state after applying Anti-Generic UX principles (After)
Type "# 2. Verify certified distinctive experience after Phase 1 & 2 remediation"
Enter
Sleep 600ms
Type "python3 scripts/audit_ui_slop.py . --format table"
Enter
Sleep 4000ms
