> [형식 안내] 단순 표=Markdown 표 · 수식=인라인 `$LaTeX$`

<!-- 1쪽 -->

**행렬과 연립방정식 수식 모음 (샘플)**

이 문서는 한글 수식의 변환 결과를 보여 주기 위해 리다소프트가 만든 샘플이다.

**1. 연립방정식**

(1) 두 미지수 $\begin{cases} 2x + 3y = 7 \\ x - y = 1 \end{cases}$

(2) 세 미지수 $\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases}$

(3) 행렬로 쓰면 $\begin{pmatrix} 2 & 3 \\ 1 & -1 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 7 \\ 1 \end{pmatrix}$

**2. 여러 가지 행렬**

(1) 단위행렬 $I_{3} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

(2) 일반 행렬 $A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$

(3) 회전 행렬 $R(\theta) = \begin{pmatrix} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{pmatrix}$

**3. 행렬식과 역행렬**

(1) 이차 행렬식 $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$

(2) 역행렬 $A^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$

(3) 고윳값 $\begin{vmatrix} 2 - \lambda & 1 \\ 1 & 2 - \lambda \end{vmatrix} = \lambda^{2} - 4 \lambda + 3 = 0$

**4. 벡터**

(1) 내적 $\overrightarrow{a} \cdot \overrightarrow{b} = | \overrightarrow{a} | | \overrightarrow{b} | \cos \theta$

(2) 크기 $| \overrightarrow{a} | = \sqrt{a_{1}^{2} + a_{2}^{2} + a_{3}^{2}}$

**5. 표 안의 수식**

|  |  |  |
| --- | --- | --- |
| 행렬 | 행렬식 | 역행렬 |
| $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ | $-2$ | $\begin{pmatrix} -2 & 1 \\ \frac{3}{2} & - \frac{1}{2} \end{pmatrix}$ |
| $\begin{pmatrix} 2 & 0 \\ 0 & 5 \end{pmatrix}$ | $10$ | $\begin{pmatrix} \frac{1}{2} & 0 \\ 0 & \frac{1}{5} \end{pmatrix}$ |