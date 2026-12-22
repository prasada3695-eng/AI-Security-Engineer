import requests
import matplotlib.pyplot as plt
from statistics import mean

def main():
    # JSON served by a local HTTP API; replace URL with supplied API if available.
    response = requests.get('http://localhost:8000/students.json', timeout=10)
    response.raise_for_status()
    students = response.json()
    scores = [float(s['score']) for s in students]
    if not scores or any(not 0 <= s <= 100 for s in scores):
        raise ValueError('Expected nonempty scores between 0 and 100')
    average = mean(scores)
    print(f'Average: {average:.2f}')
    plt.bar([s['name'] for s in students], scores)
    plt.axhline(average, linestyle='--', label=f'Average: {average:.2f}')
    plt.ylim(0, 100)
    plt.ylabel('Score'); plt.title('Student test scores'); plt.legend()
    plt.tight_layout(); plt.savefig('student_scores.png'); plt.close()

if __name__ == '__main__':
    main()
