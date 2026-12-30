FUNCTION_BLOCK FB_Zustand
  VAR_INPUT
    Stufe2 : BOOL;
    Fehler : BOOL;
    Stufe1 : BOOL;
    Init : BOOL;
    Anlaufsperre : BOOL;
    Frei : BOOL;
  END_VAR
  VAR_OUTPUT
    Zustand : INT;
  END_VAR

IF Stufe2 THEN
  Zustand := 7;
ELSIF Fehler THEN
  Zustand := 8;
ELSIF Stufe1 THEN
  Zustand := 6;
ELSIF Init THEN
  Zustand := 0;
ELSIF Anlaufsperre THEN
  Zustand := 1;
ELSIF NOT Frei THEN
  Zustand := 3;
ELSE
  Zustand := 4;
END_IF;

END_FUNCTION_BLOCK