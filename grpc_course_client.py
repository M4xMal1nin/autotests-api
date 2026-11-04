import grpc

import course_service_pb2
import course_service_pb2_grpc

# 1. Устанавливаем соединение с gRPC-сервером на localhost:50051
channel = grpc.insecure_channel('localhost:50051')

# Создаем клиент (stub) для нашего сервиса
stub = course_service_pb2_grpc.CourseServiceStub(channel)

# 2. Формируем запрос GetCourseRequest с course_id="api-course"
request = course_service_pb2.GetCourseRequest(course_id="api-course")

# 3. Вызываем метод GetCourse сервиса CourseService
response = stub.GetCourse(request)

# 4. Выводим полученный ответ в консоль
print(response)
