import { Injectable, HttpException, HttpStatus, Logger } from '@nestjs/common';
import { HttpService } from '@nestjs/axios';
import { ConfigService } from '@nestjs/config';
import { lastValueFrom } from 'rxjs';

@Injectable()
export class ChatService {
  private readonly logger = new Logger(ChatService.name);
  private readonly ragServiceUrl: string;

  constructor(
    private readonly httpService: HttpService,
    private configService: ConfigService
  ) {
    // Read from .env, fallback to localhost port 8000 (Python FastAPI default)
    this.ragServiceUrl = this.configService.get<string>('RAG_SERVICE_URL', 'http://localhost:8000');
  }

  async askQuestion(question: string): Promise<any> {
    try {
      this.logger.log(`Forwarding query to Python RAG service at ${this.ragServiceUrl}/query`);
      
      const response = await lastValueFrom(
        this.httpService.post(`${this.ragServiceUrl}/query`, { question })
      );
      
      return response.data;
      
    } catch (error) {
      this.logger.error(`Failed to connect to RAG service: ${error.message}`);
      throw new HttpException(
        'Internal RAG service is currently unavailable.',
        HttpStatus.SERVICE_UNAVAILABLE
      );
    }
  }
}
