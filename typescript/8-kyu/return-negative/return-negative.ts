export const makeNegative = (num: number): number => {
  if (num < 0) {
    return num
  } else {
    return num * -1
  }
};