import pandas as pd
from datetime import datetime

def format_prediction_output(timestamp, temp, pressure, vibration, defect_prob):
    status = "🚨 DEFECT" if defect_prob > 0.5 else "✅ PASS"
    return {
        'timestamp': timestamp.strftime('%Y-%m-%d %H:%M'),
        'temperature': f"{temp:.1f}",
        'pressure': f"{pressure:.1f}",
        'vibration': f"{vibration:.3f}",
        'defect_probability': f"{defect_prob*100:.1f}%",
        'status': status
    }

def generate_alert_message(predictions_df):
    defect_count = predictions_df['is_defect'].sum()
    total = len(predictions_df)
    defect_rate = (defect_count / total) * 100
    
    message = f"""
    ═══════════════════════════════════════════════════════
       QUALITY CONTROL ALERT REPORT
    ═══════════════════════════════════════════════════════
    
    📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}
    📊 Total Readings: {total}
    🚨 Defects Detected: {defect_count}
    📈 Defect Rate: {defect_rate:.1f}%
    
    ⚠️  Status: {'CRITICAL - Immediate Action Required' if defect_rate > 20 else 'NORMAL'}
    
    ═══════════════════════════════════════════════════════
    """
    return message
