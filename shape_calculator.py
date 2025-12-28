class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self, new_width):
        self.width = new_width

    def set_height(self, new_height):
        self.height = new_height

    def get_area(self):
        return self.height * self.width

    def get_perimeter(self):
        return 2 * self.width + 2 * self.height

    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** .5

    def get_picture(self):
        if self.height > 50 or self.width > 50:
            return "Too big for picture."

        picture = ""
        for i in range(self.height):
            picture += "".rjust(self.width, "*") + "\n"

        return picture

    def get_amount_inside(self, square):
        amount_that_fits = (self.height / square.height) * (self.width / square.height)

        return int(round(amount_that_fits))


class Square(Rectangle):
    def __init__(self, side):
        Rectangle.__init__(self, side, side)

    def __str__(self):
        return f"Square(side={self.width})"

    def set_side(self, new_side):
        self.width = new_side
        self.height = new_side

    def set_height(self, new_side):
        self.width = new_side
        self.height = new_side

    def set_width(self, new_side):
        self.width = new_side
        self.height = new_side