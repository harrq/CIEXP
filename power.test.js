
const square = (n) => {
    if (typeof n !== "number" || !Number.isFinite(n)) {
        throw new TypeError("Input must be a valid number");
    }
    return n ** 2;
};

const cube = (n) => {
    if (typeof n !== "number" || !Number.isFinite(n)) {
        throw new TypeError("Input must be a valid number");
    }
    return n ** 3;
};

const fifth_power = (n) => {
    if (typeof n !== "number" || !Number.isFinite(n)) {
        throw new TypeError("Input must be a valid number");
    }
    return n ** 5;
};


// Testing the square function
test("Square of a number", () => {
    expect(square(2)).toBe(4);
    expect(square(3)).toBe(9);
});

// Testing the cube function
test("Cube of a number", () => {
    expect(cube(2)).toBe(8);
    expect(cube(3)).toBe(27);
});

// Testing the fifth power function
test("Fifth power of a number", () => {
    expect(fifth_power(2)).toBe(32);
    expect(fifth_power(3)).toBe(243);
});

// Test for invalid input
test("Invalid input", () => {
    expect(() => square("string")).toThrow(TypeError);
    expect(() => cube("string")).toThrow(TypeError);
    expect(() => fifth_power("string")).toThrow(TypeError);
});
