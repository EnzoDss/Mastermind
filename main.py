from utils import render
from utils import secretcode
from utils import colors

def main():
    secret = secretcode.SecretCode(colors.COLORS, 4)
    print(f"{secret.code}")
    render.Render(secret).main_loop()
    
if __name__ == "__main__":
    main()
