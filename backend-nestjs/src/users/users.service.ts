import { Injectable } from '@nestjs/common';

export type User = any;

@Injectable()
export class UsersService {
  // Hardcoded simple mock user store for demonstration. 
  // In a full production setup, this would use TypeORM/Prisma to query Postgres.
  private readonly users = [
    {
      id: 1,
      username: 'admin',
      password: 'password', // To be checked directly for demo (no bcrypt)
    },
  ];

  async findOne(username: string): Promise<User | undefined> {
    return this.users.find(user => user.username === username);
  }
}
