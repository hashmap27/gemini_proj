# Gemini 컨텍스트

이 파일은 AI 기반 CLI 어시스턴트인 Gemini에게 컨텍스트를 제공합니다. 이 파일을 작성하여 Gemini가 프로젝트를 이해하고 더 관련성 높고 정확한 지원을 제공하는 데 도움을 줄 수 있습니다.

---

## 코드 프로젝트

### 프로젝트 개요

이 프로젝트는 Java 17 및 Spring Boot (버전 3.4.4 이상)으로 구축된 백엔드 API 서비스입니다. 데이터베이스로는 PostgreSQL을 사용하고, 데이터 매핑에는 MyBatis를 활용합니다.

### 빌드 및 실행

이 프로젝트는 의존성을 관리하고 애플리케이션을 빌드하기 위해 표준 Java 빌드 도구 (예: Gradle 또는 Maven)를 사용합니다.

**빌드:**
```bash
# Gradle의 경우
./gradlew build

# Maven의 경우
./mvnw clean package
```

**실행:**
```bash
# Gradle의 경우
./gradlew bootRun

# Maven의 경우
./mvnw spring-boot:run
```

**테스트:**
```bash
# Gradle의 경우
./gradlew test

# Maven의 경우
./mvnw test
```

### 개발 컨벤션

*   **코드 스타일:** 표준 Java 컨벤션을 따릅니다.
*   **API 설계:** RESTful API 설계 원칙을 준수해야 합니다.
*   **테스팅:** 단위 및 통합 테스트를 위해 JUnit 5 및 Mockito가 사용됩니다.
*   **의존성:** 의존성은 Gradle 또는 Maven에 의해 관리됩니다.
