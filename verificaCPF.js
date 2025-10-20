function validaCPF(CPF) {
    CPF = CPF.toString()
    const verificador1 = Number(CPF[9])
    const verificador2 = Number(CPF[10])
    let soma1 = 0
    let soma2 = 0
    let multiplicador1 = 10
    let multiplicador2 = 11

    if (CPF.length !== 11) {
        console.log("Tamanho de CPF inválido")
    } else {

        for (let i = 0; i < 9; i++) {
            soma1 += multiplicador1 * Number(CPF[i])
            multiplicador1--
        }

        for (let j = 0; j < 10; j++) {
            soma2 += multiplicador2 * Number(CPF[j])
            multiplicador2--
        }

        const resto1 = soma1 % 11
        const resto2 = soma2 % 11

        if ((resto1 < 2 && verificador1 !== 0) || (resto1 >= 2 && 11 - resto1 !== verificador1)) {
            console.log("CPF inválido (1º verificador)")
        }
        else if ((resto2 < 2 && verificador2 !== 0) || (resto2 >= 2 && 11 - resto2 !== verificador2)) {
            console.log("CPF inválido (2º verificador)")
        }
        else {
            console.log(`${CPF} - CPF válido`)
        }
    }
}

validaCPF(54786018880)