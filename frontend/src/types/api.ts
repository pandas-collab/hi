export interface RegisterRequest {
  email: string;
  name: string;
  password: string;
  mobile: string;
}

export interface RegisterResponse {
  id: number;
  email: string;
  name: string;
  mobile: string;
}

export interface ApiError {
  detail: string;
}
