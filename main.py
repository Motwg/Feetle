#!/home/ubuntu/Feetle/feetle/bin/python3

import constants
from Feetle import Feetle


def main():
    client = Feetle()
    client().run(constants.TOKEN)


if __name__ == '__main__':
    main()
