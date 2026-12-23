# Study dashboard

**2V0-16.25** · [[Exam readiness|Check readiness across all nine objectives]] · [[Final scenarios|Reserve for the final week]]

[[Start Here|Course guide]] · [[Course progress.base|All views]] · [[Objective tracker]] · [[Practice test coverage|Question index]]

[[How vSphere works|Find a concept by question]]

## Course map

[[Start Here|Weekly plans]] · [[Drawing notebook|All 40 days]] · [[Practice bank|Question bank]]

## Progress by week

Update **done** and **revisit** in lesson Properties or the [[Course progress.base|editable tracker]]. Each completed session represents one planned hour. Clear **revisit** once you can explain the decision without notes.

```dataview
TABLE WITHOUT ID "Week " + key AS Week,
  length(filter(rows, (r) => r.done)) + " / " + length(rows) AS Finished,
  round(100 * length(filter(rows, (r) => r.done)) / length(rows)) + "%" AS Progress,
  length(filter(rows, (r) => r.revisit)) AS Retry
WHERE course = "VCP-VVF"
GROUP BY week
SORT key ASC
```

## Next five sessions

```dataview
TABLE WITHOUT ID file.link AS Lesson, choice(revisit, "Retry", "Study") AS Focus
WHERE course = "VCP-VVF" AND !done
SORT session ASC
LIMIT 5
```

## Review queue

```dataview
LIST
WHERE course = "VCP-VVF" AND revisit
SORT session ASC
```

## Edit progress

![[Course progress.base#Up next]]

[[Drawing notebook]] · [[Reading setup]] · [[Course progress.base|All sessions and completed work]]
