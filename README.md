# OS CPU Scheduling Simulator
# OS CPU Scheduling Simulator (Modular)

פרויקט מודולרי ללימוד אלגוריתמי תזמון מעבד:
- FCFS
- Round Robin (RR)
- SJF (לא קדימתי)
- SRTF (קדימתי)
- Priority (לא קדימתי; ערך קטן = עדיפות גבוהה)

## הרצה לדוגמה
```bash
python cli.py --algo rr --quantum 2 --processes "P1:burst=5,at=0;P2:burst=3,at=1;P3:burst=8,at=2" --plot
