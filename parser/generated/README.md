# parser/generated

This folder contains the generated ANTLR Python files used by the app runtime.

If you regenerate them, use the same ANTLR version as the committed Python runtime dependency:

```powershell
java -jar C:\antlr\antlr-4.9.2-complete.jar -Dlanguage=Python3 -visitor -o parser/generated grammar/Waste.g4
```
