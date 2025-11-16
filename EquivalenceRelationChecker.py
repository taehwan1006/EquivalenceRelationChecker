def matrix_mult(A, B):
    size = len(A)
    result = [[0]*size for _ in range(size)]
    for i in range(size):
        for ii in range(size):
            for iii in range(size):
                result[i][ii] |= A[i][iii] & B[iii][ii]
    return result


def is_reflexive(matrix):
    for i in range(len(matrix)):
        if matrix[i][i] == 0:
            return False
    return True


def is_symmetric(matrix):
    for i in range(len(matrix)):
        for ii in range(i+1, len(matrix)):
            if matrix[i][ii] != matrix[ii][i]:
                return False
    return True


def is_transitive(matrix):
    size = len(matrix)
    power = [row[:] for row in matrix]
    combined = [row[:] for row in matrix]

    for _ in range(1, size):
        power = matrix_mult(power, matrix)
        for i in range(size):
            for ii in range(size):
                combined[i][ii] |= power[i][ii]
    return combined == matrix


def print_relation(matrix, A):
    for i in range(len(matrix)):
        for ii in range(len(matrix)):
            if matrix[i][ii] == 1:
                print(f"({A[i]}, {A[ii]})", end=' ')
    print()


def input_relation_matrix():
    A = [1, 2, 3, 4, 5]
    size = len(A)
    matrix = [0]*size
    print("5X5 크기의 관계 행렬 R을 행 단위로 차례대로 입력하세요.")
    for i in range(size):
        matrix[i] = list(map(int, input().split()))
    return matrix, A


def get_equivalence_class(matrix, A):
    visited = [False]*len(matrix)
    classes = []
    for i in range(len(matrix)):
        if not visited[i]:
            c = set()
            for ii in range(len(matrix)):
                c.add(A[ii])
                visited[ii] = True
            if c not in classes:
                classes.append(c)

    print(f"총 {len(classes)}개의 동치류가 존재합니다.")
    for i, cls in enumerate(classes):
        if cls:
            print(f"  동치류 [{next(iter(cls))}]: {cls}")
        else:
            print(f"  {cls} (빈 동치류)")


def get_reflexive_closure(matrix):
    ret = [r[:] for r in matrix]
    for i in range(len(matrix)):
        ret[i][i] = 1
    return ret


def get_symmetric_closure(matrix):
    ret = [r[:] for r in matrix]
    for i in range(len(matrix)):
        for ii in range(len(matrix)):
            if ret[i][ii] == 1:
                ret[ii][i] = 1
    return ret


def get_transitive_closure(matrix):
    size = len(matrix)
    pow = [r[:] for r in matrix]
    comb = [r[:] for r in matrix]

    for _ in range(1, size):
        pow = matrix_mult(pow, matrix)
        for i in range(size):
            for ii in range(size):
                comb[i][ii] |= pow[i][ii]
    return comb


def print_mat(matrix):
    for i in range(len(matrix)):
        print("  ", end='')
        print(*matrix[i], sep=' ')


def main():
    matrix, A = input_relation_matrix()
    print("\n관계 R에 포함된 순서쌍:")
    print_relation(matrix, A)
    r, s, t = is_reflexive(matrix), is_symmetric(matrix), is_transitive(matrix)
    if not r:
        print("\n 이 관계는 반사 관계가 아닙니다.")
    if not s:
        print("\n 이 관계는 대칭 관계가 아닙니다.")
    if not t:
        print("\n 이 관계는 추이 관계가 아닙니다.")

    if r and s and t:
        print("이 관계는 동치 관계 입니다.")
        print("\n 동치류를 판별하여 출력합니다.")
        get_equivalence_class(matrix, A)
    else:
        print("\n 이 관계는 동치 관계가 아닙니다.")
        print_mat(matrix)
        if not r:
            print("\n 반사 관계가 성립하지 않으므로 반사 폐포를 계산합니다.")
            cls = get_reflexive_closure(matrix)
            print_mat(cls)
            print("\n 동치 관계를 재확인합니다.")
            if is_reflexive(cls):
                print("\n 동치 관계가 확인되었기 때문에 동치류를 출력합니다.")
                get_equivalence_class(cls, A)
            else:
                print("\n 동치 관계가 확인되지 않았습니다.")
        if not s:
            print("\n 대칭 관계가 성립하지 않으므로 대칭 폐포를 계산합니다.")
            cls = get_symmetric_closure(matrix)
            print_mat(cls)
            print("\n 동치 관계를 재확인합니다.")
            if is_symmetric(cls):
                print("\n 동치 관계가 확인되었기 때문에 동치류를 출력합니다.")
                get_equivalence_class(cls, A)
            else:
                print("\n 동치 관계가 확인되지 않았습니다.")
        if not t:
            print("\n 추이 관계가 성립하지 않으므로 추이 폐포를 계산합니다.")
            cls = get_transitive_closure(matrix)
            print_mat(cls)
            print("\n 동치 관계를 재확인합니다.")
            if is_transitive(cls):
                print("\n 동치 관계가 확인되었기 때문에 동치류를 출력합니다.")
                get_equivalence_class(cls, A)
            else:
                print("\n 동치 관계가 확인되지 않았습니다.")


# 프로그램 시작
if __name__ == "__main__":
    main()
