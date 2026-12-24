import os

LINE = "3:04pm. The mug is empty, my calendar just said 'quick sync,' and I am now negotiating with the kettle like it owes me money."

def main():
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
