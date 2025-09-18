
export const loginUser = (token, remember = false) => {
    if (remember) {
        localStorage.setItem('userToken', token)
    } else {
        sessionStorage.setItem('userToken', token)
    }
    loggedIn = true
}

export const getToken = () => {
    return localStorage.getItem('userToken') || sessionStorage.getItem('userToken')
}

export const logoutUser = () => {
    localStorage.removeItem('userToken')
    sessionStorage.removeItem('userToken')
    loggedIn = false
}

export let loggedIn = false